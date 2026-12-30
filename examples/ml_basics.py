"""Pure-Python Machine Learning starter examples (standard library only).

Includes:
1. Reproducible train/test split
2. Simple Linear Regression via Gradient Descent (MSE / RMSE)
3. Binary classification metrics (Accuracy, Precision, Recall, F1)
"""

from __future__ import annotations

import math
import random


def train_test_split(
    xs: list[float], ys: list[float], test_ratio: float = 0.2, seed: int = 42
) -> tuple[list[float], list[float], list[float], list[float]]:
    if len(xs) != len(ys):
        raise ValueError("xs and ys must have the same length")
    indices = list(range(len(xs)))
    random.Random(seed).shuffle(indices)
    cut = max(1, round(len(indices) * test_ratio))
    test_idx, train_idx = indices[:cut], indices[cut:]
    return (
        [xs[i] for i in train_idx],
        [xs[i] for i in test_idx],
        [ys[i] for i in train_idx],
        [ys[i] for i in test_idx],
    )


def fit_linear_regression(
    xs: list[float], ys: list[float], lr: float = 0.01, epochs: int = 500
) -> tuple[float, float]:
    """Fit y = w * x + b using batch gradient descent on MSE."""
    w, b = 0.0, 0.0
    n = len(xs)
    for _ in range(epochs):
        dw = sum(2 * ((w * x + b) - y) * x for x, y in zip(xs, ys)) / n
        db = sum(2 * ((w * x + b) - y) for x, y in zip(xs, ys)) / n
        w -= lr * dw
        b -= lr * db
    return w, b


def mse_rmse(y_true: list[float], y_pred: list[float]) -> tuple[float, float]:
    mse = sum((yt - yp) ** 2 for yt, yp in zip(y_true, y_pred)) / len(y_true)
    return mse, math.sqrt(mse)


def classification_metrics(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    accuracy = (tp + tn) / len(y_true)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def main() -> None:
    # 1) Linear regression on y ≈ 2x + 3
    xs = [float(i) for i in range(1, 11)]
    ys = [2.0 * x + 3.0 for x in xs]
    x_tr, x_te, y_tr, y_te = train_test_split(xs, ys, test_ratio=0.2, seed=42)
    w, b = fit_linear_regression(x_tr, y_tr, lr=0.01, epochs=1500)
    preds = [w * x + b for x in x_te]
    mse, rmse = mse_rmse(y_te, preds)
    print(f"Linear Regression -> learned w={w:.3f}, b={b:.3f} (true: w=2.0, b=3.0)")
    print(f"Test error        -> MSE={mse:.6f}, RMSE={rmse:.6f}")

    # 2) Binary classification metrics
    y_true = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
    y_pred = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
    metrics = classification_metrics(y_true, y_pred)
    print("Classification    ->", {k: round(v, 3) for k, v in metrics.items()})


if __name__ == "__main__":
    main()
