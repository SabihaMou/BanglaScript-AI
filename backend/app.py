
import io
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from torch import nn

from training.cnn import BanglaCNN


ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "cnn_model_84.pt"
LABELS_PATH = ROOT / "labels_84.json"
METRICS_PATH = ROOT / "artifacts" / "cnn_metrics_84.json"

app = FastAPI(
    title="BanglaScript AI",
    description="Bengali handwritten character recognition API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


def preprocess(image: Image.Image) -> np.ndarray:
    """
    Keep preprocessing consistent with the original CNN training.
    Returns a grayscale 64x64 image with white background.
    """
    image = image.convert("L")
    array = np.asarray(image)

    if np.median(array) < 110:
        array = 255 - array

    mask = array < 220

    if not np.any(mask):
        return np.full((64, 64), 255, dtype=np.uint8)

    ys, xs = np.where(mask)

    left = max(0, int(xs.min()) - 4)
    top = max(0, int(ys.min()) - 4)
    right = min(array.shape[1], int(xs.max()) + 5)
    bottom = min(array.shape[0], int(ys.max()) + 5)

    cropped = Image.fromarray(
        array[top:bottom, left:right]
    )

    cropped.thumbnail((48, 48), Image.Resampling.LANCZOS)

    canvas = Image.new("L", (64, 64), 255)

    x = (64 - cropped.width) // 2
    y = (64 - cropped.height) // 2

    canvas.paste(cropped, (x, y))

    return np.asarray(canvas, dtype=np.uint8)


def read_labels(classes):
    labels = {str(class_id): str(class_id) for class_id in classes}

    if LABELS_PATH.is_file():
        try:
            with LABELS_PATH.open("r", encoding="utf-8") as file:
                saved_labels = json.load(file)

            if isinstance(saved_labels, dict):
                for class_id in classes:
                    key = str(class_id)
                    value = saved_labels.get(key)

                    if isinstance(value, str) and value.strip():
                        labels[key] = value.strip()

        except (OSError, ValueError) as exc:
            print(f"Warning: Could not read Bengali labels: {exc}")

    return labels


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"84-class CNN checkpoint not found: {MODEL_PATH}"
        )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location="cpu",
        weights_only=False,
    )

    if not isinstance(checkpoint, dict):
        raise RuntimeError("Invalid CNN checkpoint format.")

    state_dict = checkpoint.get("state_dict")

    if state_dict is None:
        state_dict = checkpoint.get("model_state_dict")

    if state_dict is None:
        raise RuntimeError(
            "Checkpoint does not contain model weights."
        )

    classes = checkpoint.get("classes")

    if classes is None:
        raise RuntimeError(
            "Checkpoint does not contain class IDs."
        )

    classes = [str(class_id) for class_id in classes]

    if len(classes) != 84:
        raise RuntimeError(
            f"Expected 84 classes, found {len(classes)}."
        )

    model = BanglaCNN(num_classes=len(classes))
    model.load_state_dict(state_dict)
    model.eval()

    return {
        "model": model,
        "classes": classes,
    }


def get_bundle():
    try:
        return load_model()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Unable to load CNN model: {exc}",
        ) from exc


@app.get("/")
def home():
    return {
        "name": "BanglaScript AI",
        "status": "running",
        "model": "84-class CNN",
    }


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "model_available": MODEL_PATH.is_file(),
    }


@app.get("/api/model")
def model_info():
    bundle = get_bundle()
    classes = bundle["classes"]
    labels = read_labels(classes)

    evaluation = {}

    if METRICS_PATH.is_file():
        try:
            with METRICS_PATH.open("r", encoding="utf-8") as file:
                evaluation = json.load(file)
        except (OSError, ValueError):
            evaluation = {}

    return {
        "classes": labels,
        "class_count": len(classes),
        "dataset": "BanglaLekha-Isolated",
        "mapping_status": "partially_verified",
        "evaluation": evaluation,
    }


@app.post("/api/predict")
async def predict(file: UploadFile = File(...)):
    bundle = get_bundle()

    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload an image.",
        )

    try:
        content = await file.read()

        if not content:
            raise ValueError("Uploaded image is empty.")

        image = Image.open(io.BytesIO(content))
        image.load()

    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid image: {exc}",
        ) from exc

    processed = preprocess(image)

    array = (
        255.0 - processed.astype(np.float32)
    ) / 255.0

    tensor = torch.from_numpy(
        array[None, None, :, :]
    )

    model = bundle["model"]
    classes = bundle["classes"]
    labels = read_labels(classes)

    with torch.inference_mode():
        logits = model(tensor)
        probabilities = torch.softmax(logits, dim=1)[0]

    top_k = min(3, len(classes))

    scores, indices = torch.topk(
        probabilities,
        k=top_k,
    )

    predictions = []

    for score, index in zip(
        scores.tolist(),
        indices.tolist(),
    ):
        class_id = classes[index]

        predictions.append(
            {
                "class_id": class_id,
                "label": labels.get(class_id, class_id),
                "confidence": float(score),
                "probability": float(score),
            }
        )

    best = predictions[0]

    return {
        "class_id": best["class_id"],
        "label": best["label"],
        "confidence": best["confidence"],
        "predictions": predictions,
        "top3": predictions,
        "mapping_status": "partially_verified",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "backend.app:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
