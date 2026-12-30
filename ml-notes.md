# Machine Learning Fundamentals — Notes

Concise reference notes bridging classical **Machine Learning** into **Deep Learning** and **Generative AI**.

## 1. Learning Paradigms
| Paradigm | Data | Example Tasks |
| :--- | :--- | :--- |
| **Supervised** | Labeled (`X → y`) | Spam detection, price prediction, sentiment classification |
| **Unsupervised** | Unlabeled (`X`) | Customer clustering, dimensionality reduction, anomaly detection |
| **Reinforcement** | Rewards / environment | Game playing, robotics, RLHF for LLM alignment |

## 2. Core Workflow
1. **Frame the problem:** Regression (continuous number) vs Classification (discrete label).
2. **Collect & inspect data:** Check missing values, duplicates, class imbalance, and outliers.
3. **Split before fitting:** `Train` (learn weights) → `Validation` (tune hyperparameters) → `Test` (final unbiased check). Prevent **data leakage**.
4. **Baseline first:** Beat a simple baseline (mean/majority/linear model) before trying complex models.
5. **Evaluate with the right metric:** Never rely on accuracy alone for imbalanced classes.
6. **Iterate:** Improve features, data quality, regularization, or model family.

## 3. Key Evaluation Metrics
- **Regression:**
  - `MAE` = mean absolute error (same units as target, robust to outliers)
  - `MSE` / `RMSE` = penalizes large errors heavily
  - `R²` = fraction of variance explained (1.0 is perfect)
- **Classification (from `TP`, `FP`, `TN`, `FN`):**
  - `Accuracy` = `(TP + TN) / total`
  - `Precision` = `TP / (TP + FP)` *(when false alarms are costly)*
  - `Recall` = `TP / (TP + FN)` *(when missing positives is costly)*
  - `F1` = harmonic mean of precision and recall

## 4. Bias–Variance Tradeoff
- **High Bias (Underfitting):** Model is too simple — high train error *and* high test error.
  - *Fixes:* better features, more capacity, train longer, less regularization.
- **High Variance (Overfitting):** Model memorizes noise — low train error, high test error.
  - *Fixes:* more/cleaner data, regularization (`L1`/`L2`), dropout, simpler model, cross-validation.

## 5. How ML Connects to GenAI
- **Linear Algebra & Loss Functions** → Neural network layers & backpropagation.
- **Gradient Descent** → Training Transformers and LoRA fine-tuning.
- **Embeddings & Cosine Similarity** → RAG retrieval & vector databases.
- **Eval Metrics & Splits** → Golden LLM evaluation datasets & A/B prompt testing.

See runnable implementations in [`examples/ml_basics.py`](./examples/ml_basics.py) and full day-by-day notebooks in [`genai-2027`](https://github.com/omkar333333/genai-2027).
