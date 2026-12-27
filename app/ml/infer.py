"""
infer.py — Modul inferensi TFLite untuk RempahLens.
Kedua model (mobilenet & cnn_custom) sudah menyertakan layer preprocessing
di dalam graph TFLite-nya, jadi input yang dikirim cukup piksel mentah 0-255.
"""

import os
import pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).parent.parent.parent
MODELS_DIR = ROOT / "models"

_interpreters: dict = {}
_class_names: list[str] | None = None


def _load_class_names() -> list[str]:
    global _class_names
    if _class_names is None:
        path = MODELS_DIR / "class_names.txt"
        if not path.exists():
            raise FileNotFoundError(f"class_names.txt tidak ditemukan di {MODELS_DIR}")
        with open(path, encoding="utf-8") as f:
            _class_names = [l.strip() for l in f if l.strip()]
    return _class_names


def _load_interpreter(model_key: str):
    """Lazy-load TFLite interpreter; cached setelah load pertama."""
    if model_key not in _interpreters:
        fname = "mobilenet.tflite" if model_key == "mobilenet" else "cnn_custom.tflite"
        path = MODELS_DIR / fname
        if not path.exists():
            raise FileNotFoundError(
                f"Model {fname} tidak ditemukan di {MODELS_DIR}.\n"
                "Pastikan file model sudah diletakkan di folder models/."
            )
        try:
            import tensorflow as tf
            interp = tf.lite.Interpreter(model_path=str(path))
            interp.allocate_tensors()
        except ImportError:
            raise ImportError("TensorFlow tidak terinstall. Jalankan: pip install tensorflow")
        _interpreters[model_key] = interp
    return _interpreters[model_key]


def _preprocess(img: Image.Image, model_key: str, interp_size: tuple | None = None) -> np.ndarray:
    """
    Resize gambar sesuai shape input tensor model (dinamis).

    PENTING: kedua model .tflite SUDAH membawa layer preprocessing di dalam
    graph-nya sendiri:
      - mobilenet  : keras.applications.mobilenet_v2.preprocess_input  (127.5 - 1)
      - cnn_custom : layers.Rescaling(1./255)
    Jadi di sini cukup kirim piksel mentah 0-255. Kalau diproses lagi di sini
    (double preprocessing), nilai piksel jadi hampir seragam dan model selalu
    menebak kelas yang sama.
    """
    size = interp_size if interp_size else (224, 224)
    # Tensor shape (1, H, W, C) → ambil (H, W)
    if len(size) == 1:
        size = (size[0], size[0])
    img_rgb = img.convert("RGB").resize((size[1], size[0]), Image.LANCZOS)
    arr = np.array(img_rgb, dtype=np.float32)   # piksel mentah 0-255
    return np.expand_dims(arr, axis=0)


def predict(img: Image.Image, model_key: str = "mobilenet", top_k: int = 5) -> list[dict]:
    """
    Jalankan inferensi TFLite.
    Return: list of dict {"class": str, "confidence": float} urut confidence turun.
    """
    class_names = _load_class_names()
    interp      = _load_interpreter(model_key)

    in_det  = interp.get_input_details()[0]
    out_det = interp.get_output_details()[0]

    # Baca shape input tensor: (1, H, W, 3) → resize gambar ke H×W
    inp_shape = tuple(in_det["shape"])
    img_hw = (int(inp_shape[1]), int(inp_shape[2]))
    inp   = _preprocess(img, model_key, interp_size=img_hw)

    # Pastikan dtype sesuai tensor
    inp = inp.astype(in_det["dtype"])

    interp.set_tensor(in_det["index"], inp)
    interp.invoke()
    probs = interp.get_tensor(out_det["index"])[0]

    # Softmax jika output bukan probabilitas (logits)
    probs = np.asarray(probs, dtype=np.float64)
    if probs.min() < 0 or probs.sum() and abs(probs.sum() - 1.0) > 1e-3:
        exp = np.exp(probs - probs.max())
        probs = exp / exp.sum()

    top_idx = np.argsort(probs)[::-1][:top_k]
    n = len(class_names)
    return [
        {"class": class_names[i], "confidence": float(probs[i])}
        for i in top_idx if i < n
    ]


def available_models() -> list[str]:
    found = []
    for key, fname in [("mobilenet", "mobilenet.tflite"), ("cnn_custom", "cnn_custom.tflite")]:
        if (MODELS_DIR / fname).exists():
            found.append(key)
    return found
