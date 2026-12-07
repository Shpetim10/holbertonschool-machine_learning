# Unsupervised Learning

Exercises on unsupervised learning with `scikit-learn`: finding structure in
data that has no labels. The project covers standardization, dimensionality
reduction with PCA, and clustering with K-Means and agglomerative
(hierarchical) clustering.

## Quick start

```bash
pip install numpy scikit-learn
cd machine_learning/unsupervised_learning
```

Each task is a file `N-name.py` with one function. The file names start with
a digit, so import them with `__import__`:

```python
Standardize = __import__('0-standardize').Standardize
```

## Tasks

| Task | File | What it does |
| --- | --- | --- |
| 0 | `0-standardize.py` | `Standardize(X)` scales every column of `X` to mean 0 and standard deviation 1 with `StandardScaler`, and returns a NumPy array. |
| 1 | `1-pca.py` | Not implemented yet. |
| 2 | `2-k_means.py` | Not implemented yet. |
| 3 | `3-optimal_k.py` | Not implemented yet. |
| 4 | `4-agglomerative.py` | Not implemented yet. |

## Notes

- Standardize before PCA and clustering. These methods compare distances or
  variances, so a feature measured in large units would otherwise dominate.
- `Standardize` uses the population standard deviation (divides by `n`). A
  constant column becomes all zeros instead of raising a division error.
- The scaler is fitted on the data it transforms. With a train/test split,
  fit it on the training set only and reuse it for the test set.
