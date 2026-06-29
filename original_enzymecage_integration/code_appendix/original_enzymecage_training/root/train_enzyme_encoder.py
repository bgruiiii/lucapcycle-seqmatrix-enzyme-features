"""
ESM-C 酶编码器训练脚本 (PyTorch)
=================================
用自监督对比学习训练 MLP 编码器，将 ESM-C 蛋白质嵌入映射到统一 64 维向量空间。

策略: 同一蛋白质的 sequence_mean 和 pocket_mean 构成正样本对 (两个视图)
      不同蛋白质的特征构成负样本对

环境: conda activate py310
"""

import argparse
import logging
import os
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, Dataset

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


# ── 配置 ──────────────────────────────────────────────────
@dataclass
class Config:
    target_dim: int = 64
    hidden_dim: int = 256
    dropout: float = 0.2
    lr: float = 1e-3
    weight_decay: float = 1e-4
    epochs: int = 150
    batch_size: int = 64
    temperature: float = 0.07
    patience: int = 25
    seed: int = 42
    device: str = "auto"


# ── 数据集 ────────────────────────────────────────────────
class ESMCDataset(Dataset):
    """ESM-C 双视图数据集: sequence_mean vs pocket_mean"""

    def __init__(self, data_dir: str):
        self.uids = []
        seq_means = []
        pocket_means = []

        files = sorted([f for f in os.listdir(data_dir) if f.endswith("_esm_c_sequence_mean.npy")])
        for f in files:
            uid = f.replace("_esm_c_sequence_mean.npy", "")
            seq_path = os.path.join(data_dir, f)
            pocket_path = os.path.join(data_dir, f"{uid}_esm_c_pocket_node.npy")

            if not os.path.exists(pocket_path):
                continue

            seq_mean = np.load(seq_path)
            pocket_node = np.load(pocket_path)  # [n_residues, 1152]
            pocket_mean = pocket_node.mean(axis=0)

            # 检查 NaN
            if np.any(np.isnan(seq_mean)) or np.any(np.isnan(pocket_mean)):
                continue

            self.uids.append(uid)
            seq_means.append(seq_mean)
            pocket_means.append(pocket_mean)

        self.seq_means = torch.FloatTensor(np.array(seq_means))
        self.pocket_means = torch.FloatTensor(np.array(pocket_means))

        logger.info(f"Loaded {len(self.uids)} proteins")

    def __len__(self):
        return len(self.uids)

    def __getitem__(self, idx):
        return self.seq_means[idx], self.pocket_means[idx]


# ── 模型 ──────────────────────────────────────────────────
class EnzymeEncoder(nn.Module):
    """MLP 编码器: ESM-C [1152] → [64]"""

    def __init__(self, config: Config):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(1152, config.hidden_dim),
            nn.BatchNorm1d(config.hidden_dim),
            nn.GELU(),
            nn.Dropout(config.dropout),
            nn.Linear(config.hidden_dim, config.hidden_dim // 2),
            nn.BatchNorm1d(config.hidden_dim // 2),
            nn.GELU(),
            nn.Dropout(config.dropout),
            nn.Linear(config.hidden_dim // 2, config.target_dim),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return F.normalize(self.encoder(x), dim=-1)


# ── 损失函数 ──────────────────────────────────────────────
def info_nce_loss(emb_a: torch.Tensor, emb_b: torch.Tensor, temperature: float) -> torch.Tensor:
    """InfoNCE: 对角线为正样本"""
    sim = emb_a @ emb_b.T / temperature
    labels = torch.arange(sim.size(0), device=sim.device)
    return F.cross_entropy(sim, labels)


# ── 评估 ──────────────────────────────────────────────────
@torch.no_grad()
def evaluate(model: EnzymeEncoder, dataset: ESMCDataset, device: str) -> dict:
    """评估: sequence→pocket 和 pocket→sequence 检索准确率"""
    model.eval()
    loader = DataLoader(dataset, batch_size=len(dataset), shuffle=False)
    seqs, pockets = next(iter(loader))
    seqs, pockets = seqs.to(device), pockets.to(device)

    emb_s = model(seqs)
    emb_p = model(pockets)
    n = emb_s.size(0)

    results = {}
    for name, query, cand in [("seq→pocket", emb_s, emb_p), ("pocket→seq", emb_p, emb_s)]:
        sim = query @ cand.T
        for k in [1, 3, 5, 10]:
            if k > n:
                continue
            top_k = sim.topk(k, dim=-1).indices
            correct = (top_k == torch.arange(n, device=device).unsqueeze(1)).any(dim=1).sum().item()
            results[f"{name} Top-{k}"] = correct / n

    # 嵌入空间质量
    results["正样本距离均值"] = (1 - (emb_s * emb_p).sum(dim=-1)).mean().item()
    # 负样本距离 (随机采样)
    rand_idx = torch.randperm(n, device=device)
    results["负样本距离均值"] = (1 - (emb_s * emb_p[rand_idx]).sum(dim=-1)).mean().item()

    return results


# ── 训练 ──────────────────────────────────────────────────
def train(model: EnzymeEncoder, dataset: ESMCDataset, config: Config) -> dict:
    device = resolve_device(config.device)
    model = model.to(device)

    optimizer = torch.optim.AdamW(model.parameters(), lr=config.lr, weight_decay=config.weight_decay)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=config.epochs)

    seqs = dataset.seq_means.to(device)
    pockets = dataset.pocket_means.to(device)
    n = len(dataset)

    best_loss = float("inf")
    patience_counter = 0
    best_state = None

    for epoch in range(config.epochs):
        model.train()
        indices = torch.randperm(n, device=device)
        epoch_loss = 0.0
        n_batches = 0

        for i in range(0, n, config.batch_size):
            batch_idx = indices[i : i + config.batch_size]
            if len(batch_idx) < 2:
                continue

            emb_s = model(seqs[batch_idx])
            emb_p = model(pockets[batch_idx])

            # 双向对比损失
            loss_sp = info_nce_loss(emb_s, emb_p, config.temperature)
            loss_ps = info_nce_loss(emb_p, emb_s, config.temperature)
            loss = (loss_sp + loss_ps) / 2

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            epoch_loss += loss.item()
            n_batches += 1

        scheduler.step()
        epoch_loss /= max(n_batches, 1)

        if (epoch + 1) % 10 == 0 or epoch == 0:
            metrics = evaluate(model, dataset, device)
            top1 = metrics.get("seq→pocket Top-1", 0)
            top5 = metrics.get("seq→pocket Top-5", 0)
            pos_d = metrics.get("正样本距离均值", 0)
            neg_d = metrics.get("负样本距离均值", 0)
            logger.info(
                f"Epoch {epoch+1:3d} | Loss: {epoch_loss:.4f} | "
                f"s→p Top1: {top1:.0%} Top5: {top5:.0%} | "
                f"pos_d: {pos_d:.3f} neg_d: {neg_d:.3f}"
            )

        if epoch_loss < best_loss - 1e-4:
            best_loss = epoch_loss
            patience_counter = 0
            best_state = {k: v.cpu().clone() for k, v in model.state_dict().items()}
        else:
            patience_counter += 1
            if patience_counter >= config.patience:
                logger.info(f"Early stopping at epoch {epoch+1}")
                break

    if best_state:
        model.load_state_dict(best_state)
    return evaluate(model, dataset, device)


def resolve_device(device: str) -> str:
    if device == "auto":
        if torch.backends.mps.is_available():
            return "mps"
        elif torch.cuda.is_available():
            return "cuda"
        return "cpu"
    return device


# ── 保存 ──────────────────────────────────────────────────
def save_model(model: EnzymeEncoder, output_dir: Path, config: Config):
    output_dir.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), output_dir / "enzyme_encoder.pt")
    # 保存配置
    import json
    with open(output_dir / "config.json", "w") as f:
        json.dump({"target_dim": config.target_dim, "hidden_dim": config.hidden_dim}, f)
    logger.info(f"Model saved to {output_dir}")


# ── 主入口 ────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="ESM-C 酶编码器训练")
    parser.add_argument("--data_dir", type=str, required=True, help="ESM-C 特征目录")
    parser.add_argument("--output_dir", type=str, default="models", help="模型输出目录")
    parser.add_argument("--target_dim", type=int, default=64)
    parser.add_argument("--hidden_dim", type=int, default=256)
    parser.add_argument("--dropout", type=float, default=0.2)
    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--batch_size", type=int, default=64)
    parser.add_argument("--temperature", type=float, default=0.07)
    parser.add_argument("--patience", type=int, default=25)
    parser.add_argument("--device", type=str, default="auto")
    args = parser.parse_args()

    config = Config(
        target_dim=args.target_dim,
        hidden_dim=args.hidden_dim,
        dropout=args.dropout,
        epochs=args.epochs,
        lr=args.lr,
        batch_size=args.batch_size,
        temperature=args.temperature,
        patience=args.patience,
        device=args.device,
    )

    torch.manual_seed(config.seed)
    np.random.seed(config.seed)

    # 加载数据
    dataset = ESMCDataset(args.data_dir)
    if len(dataset) < 2:
        logger.error("样本数不足")
        sys.exit(1)

    device = resolve_device(config.device)
    logger.info(f"Dataset: {len(dataset)} proteins | Device: {device}")

    # 模型
    model = EnzymeEncoder(config)
    total_params = sum(p.numel() for p in model.parameters())
    logger.info(f"Model params: {total_params:,}")

    # 训练
    final_metrics = train(model, dataset, config)

    # 保存
    save_model(model, Path(args.output_dir), config)

    # 最终评估
    print("\n" + "=" * 60)
    print("最终评估")
    print("=" * 60)
    for k, v in final_metrics.items():
        if isinstance(v, float):
            print(f"  {k}: {v:.4f}" if "距离" in k else f"  {k}: {v:.2%}")


if __name__ == "__main__":
    main()
