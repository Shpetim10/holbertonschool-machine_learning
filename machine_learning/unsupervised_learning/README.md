# Unsupervised Learning

Exercises on unsupervised learning with `scikit-learn`: finding structure in
data that has no labels. The project covers standardization, dimensionality
reduction with PCA, and clustering with K-Means and agglomerative
(hierarchical) clustering.

The follow-up project, [clustering](../../unsupervised_learning/clustering/README.md),
lives in the top-level `unsupervised_learning/` folder. It builds K-means and
Gaussian Mixture Models from scratch with NumPy, then uses `scikit-learn` and
`scipy` for the same jobs.

## Quick start

```bash
pip install numpy scikit-learn
cd machine_learning/unsupervised_learning
```

Each task is a file `N-name.py` with one function. The file names start with
a digit, so import them with `__import__`:

```python
Standardize = __import__('0-standardize').Standardize
Apply_PCA = __import__('1-pca').Apply_PCA

X_pca, pca = Apply_PCA(Standardize(X), 2, 0)
```

## Tasks

| Task | File | What it does |
| --- | --- | --- |
| 0 | `0-standardize.py` | `Standardize(X)` scales every column of `X` to mean 0 and standard deviation 1 with `StandardScaler`, and returns a NumPy array. |
| 1 | `1-pca.py` | `Apply_PCA(X, n_components, random_state)` fits a `PCA` on `X` and returns a tuple: the data projected onto its first `n_components` principal components, and the fitted `PCA` (use its `transform` to project new points, such as cluster centroids). |
| 2 | `2-k_means.py` | `K_Means(X, n_clusters, random_state)` fits a `KMeans` with `n_clusters` clusters on `X` and returns the fitted model (`labels_`, `cluster_centers_`, `inertia_`). |
| 3 | `3-optimal_k.py` | `optimal_k(X, max_clusters, random_state)` fits `K_Means` for every k from 2 to `max_clusters` and returns three lists: the k values, the inertia of each fit (for the elbow method) and its silhouette score. |
| 4 | `4-agglomerative.py` | `Agglomerative_Clustering(X, n_clusters, random_state, n_components, use_pca_data=True)` optionally reduces `X` with `Apply_PCA`, fits an `AgglomerativeClustering` with Ward linkage, and returns the fitted model, the data it was fitted on and its silhouette score (`None` when `n_clusters` is 1). |

## Notes

- Standardize before PCA and clustering. These methods compare distances or
  variances, so a feature measured in large units would otherwise dominate.
- `Standardize` uses the population standard deviation (divides by `n`). A
  constant column becomes all zeros instead of raising a division error.
- `n_components` can also be a float between 0 and 1: PCA then keeps as
  many components as needed to explain that share of the variance. On the
  standardized Wine dataset (13 features), 2 components explain 55% of the
  variance and 0.9 keeps 8 components.
- The signs of the components are arbitrary: a component and its negative
  describe the same axis, so only compare results up to sign.
- `random_state` only matters when scikit-learn uses its randomized solver,
  which it picks for large datasets. On small data the result is exact.
- The scaler is fitted on the data it transforms. With a train/test split,
  fit it on the training set only and reuse it for the test set.
