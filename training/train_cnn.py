
import argparse
import json
import random
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
)
from sklearn.model_selection import train_test_split
from torch import nn
from torch.utils.data import DataLoader, Dataset

from backend.app import preprocess
from training.cnn import BanglaCNN


# ============================================================
# Dataset: load images from disk only when needed
# ============================================================

class BanglaDataset(Dataset):
    def __init__(self, paths, targets):
        self.paths = paths
        self.targets = targets

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, index):
        path = self.paths[index]
        label = self.targets[index]

        with Image.open(path) as image:
            processed = preprocess(image)

        # Convert only this image, not the entire dataset.
        array = np.asarray(processed, dtype=np.uint8)

        # CNN expects black background with white strokes.
        array = (
            255.0 - array.astype(np.float32)
        ) / 255.0

        tensor = torch.from_numpy(
            array.copy()
        ).unsqueeze(0)

        return tensor, torch.tensor(
            label, dtype=torch.long
        )


# ============================================================
# Collect dataset paths without loading image contents
# ============================================================

def collect_dataset(root, limit_per_class=0):
    classes = [str(i) for i in range(1, 85)]

    paths = []
    targets = []

    rng = random.Random(42)

    print("Checking all 84 classes...", flush=True)

    for index, class_id in enumerate(classes):
        folder = root / class_id

        if not folder.is_dir():
            raise RuntimeError(
                f"Missing dataset folder: {folder}"
            )

        files = sorted(
            p for p in folder.iterdir()
            if p.is_file()
            and p.suffix.lower() in {
                ".png", ".jpg", ".jpeg", ".bmp"
            }
        )

        rng.shuffle(files)

        if limit_per_class > 0:
            files = files[:limit_per_class]

        if len(files) < 2:
            raise RuntimeError(
                f"Not enough images in class {class_id}"
            )

        paths.extend(files)
        targets.extend([index] * len(files))

        print(
            f"Class {class_id}: {len(files)} images",
            flush=True
        )

    return classes, paths, np.asarray(
        targets, dtype=np.int64
    )


# ============================================================
# Training
# ============================================================

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--data",
        default="data/Images"
    )

    parser.add_argument(
        "--epochs",
        type=int,
        default=10
    )

    parser.add_argument(
        "--batch-size",
        type=int,
        default=32
    )

    parser.add_argument(
        "--limit-per-class",
        type=int,
        default=0
    )

    args = parser.parse_args()

    random.seed(42)
    np.random.seed(42)
    torch.manual_seed(42)

    # Suitable starting configuration for Windows CPU.
    torch.set_num_threads(4)

    root = Path(args.data)

    classes, paths, targets = collect_dataset(
        root,
        args.limit_per_class
    )

    indices = np.arange(len(paths))

    train_idx, test_idx = train_test_split(
        indices,
        test_size=0.2,
        stratify=targets,
        random_state=42
    )

    train_paths = [paths[i] for i in train_idx]
    test_paths = [paths[i] for i in test_idx]

    train_targets = targets[train_idx].tolist()
    test_targets = targets[test_idx].tolist()

    train_dataset = BanglaDataset(
        train_paths,
        train_targets
    )

    test_dataset = BanglaDataset(
        test_paths,
        test_targets
    )

    train_loader = DataLoader(
        train_dataset,
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=0
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=0
    )

    device = torch.device(
        "cuda" if torch.cuda.is_available()
        else "cpu"
    )

    print("\nDataset summary:")
    print(f"Total images: {len(paths)}")
    print(f"Training images: {len(train_idx)}")
    print(f"Testing images: {len(test_idx)}")
    print(f"Classes: {len(classes)}")
    print(f"Device: {device}")

    model = BanglaCNN(
        num_classes=len(classes)
    ).to(device)

    criterion = nn.CrossEntropyLoss()

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=0.001
    )

    print(
        "\nStarting 84-class CNN training...\n",
        flush=True
    )

    # ========================================================
    # Training epochs
    # ========================================================

    for epoch in range(args.epochs):
        model.train()

        total_loss = 0.0
        total_correct = 0
        total_seen = 0

        for batch_number, (xb, yb) in enumerate(
            train_loader, start=1
        ):
            xb = xb.to(device)
            yb = yb.to(device)

            optimizer.zero_grad()

            outputs = model(xb)

            loss = criterion(outputs, yb)

            loss.backward()
            optimizer.step()

            batch_size = yb.size(0)

            total_loss += (
                loss.item() * batch_size
            )

            total_correct += (
                (outputs.argmax(dim=1) == yb)
                .sum()
                .item()
            )

            total_seen += batch_size

            if batch_number % 200 == 0:
                print(
                    f"Epoch {epoch + 1}/{args.epochs} "
                    f"| Batch {batch_number}/"
                    f"{len(train_loader)}",
                    flush=True
                )

        epoch_loss = total_loss / total_seen

        epoch_accuracy = (
            total_correct / total_seen
        )

        print(
            f"Epoch {epoch + 1}/{args.epochs} "
            f"- Loss: {epoch_loss:.4f} "
            f"- Train accuracy: "
            f"{epoch_accuracy:.4f}",
            flush=True
        )

    # ========================================================
    # Evaluation
    # ========================================================

    print(
        "\nEvaluating the trained model...",
        flush=True
    )

    model.eval()

    predictions = []
    actual = []

    with torch.no_grad():
        for xb, yb in test_loader:
            xb = xb.to(device)

            outputs = model(xb)

            predicted = outputs.argmax(dim=1)

            predictions.extend(
                predicted.cpu().tolist()
            )

            actual.extend(yb.tolist())

    accuracy = accuracy_score(
        actual,
        predictions
    )

    macro_f1 = f1_score(
        actual,
        predictions,
        average="macro",
        zero_division=0
    )

    metrics = {
        "accuracy": float(accuracy),
        "macro_f1": float(macro_f1),
        "classes": len(classes),
        "total_images": len(paths),
        "train_count": len(train_idx),
        "test_count": len(test_idx),
        "epochs": args.epochs,
        "batch_size": args.batch_size,
        "device": str(device),
        "split": (
            "stratified image-level random; "
            "not writer-independent"
        ),
        "mapping_status": (
            "numeric class IDs; "
            "Bengali Unicode mapping unverified"
        )
    }

    # ========================================================
    # Save model and results
    # ========================================================

    Path("models").mkdir(
        parents=True,
        exist_ok=True
    )

    Path("artifacts").mkdir(
        parents=True,
        exist_ok=True
    )

    model_path = Path(
        "models/cnn_model_84.pt"
    )

    torch.save(
        {
            "state_dict": model.cpu().state_dict(),
            "classes": classes,
            "labels": {
                class_id: class_id
                for class_id in classes
            },
            "architecture": "BanglaCNN",
            "mapping_status": "numeric_only"
        },
        model_path
    )

    metrics_path = Path(
        "artifacts/cnn_metrics_84.json"
    )

    metrics_path.write_text(
        json.dumps(
            metrics,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    matrix = confusion_matrix(
        actual,
        predictions,
        labels=list(range(84))
    )

    confusion_path = Path(
        "artifacts/cnn_confusion_matrix_84.json"
    )

    confusion_path.write_text(
        json.dumps(
            {
                "classes": classes,
                "matrix": matrix.tolist()
            },
            indent=2
        ),
        encoding="utf-8"
    )

    print("\n" + "=" * 45)
    print("TRAINING COMPLETED")
    print("=" * 45)

    print(
        json.dumps(
            metrics,
            indent=2,
            ensure_ascii=False
        )
    )

    print(f"\nSaved model: {model_path}")
    print(f"Saved metrics: {metrics_path}")
    print(
        f"Saved confusion matrix: "
        f"{confusion_path}"
    )


if __name__ == "__main__":
    main()
