# Clustering

Exercises on clustering data that has no labels. Tasks 0 to 9 build K-means
and Gaussian Mixture Models (GMMs) from scratch with NumPy: K-means, the
elbow method, the expectation maximization (EM) algorithm and model
selection with the Bayesian Information Criterion (BIC). Tasks 10 to 12 do
the same jobs with `scikit-learn` and `scipy`, and add agglomerative
(hierarchical) clustering.

## Quick start

```bash
pip install numpy scipy scikit-learn matplotlib
cd machine_learning/unsupervised_learning/clustering
```

Each task is a file `N-name.py` with one function. The file names start with
a digit, so import them with `__import__`:

```python
expectation_maximization = __import__('8-EM').expectation_maximization

pi, m, S, g, l = expectation_maximization(X, 4, verbose=True)
clss = g.argmax(axis=0)
```

## Tasks

| Task | File | What it does |
| --- | --- | --- |
| 0 | `0-initialize.py` | `initialize(X, k)` picks `k` random K-means centroids, each coordinate drawn uniformly between the minimum and maximum of `X` along that dimension. |
| 1 | `1-kmeans.py` | `kmeans(X, k, iterations=1000)` runs K-means and returns the centroids `C` and the cluster index of each point `clss`. A centroid left with no points is redrawn at random, and the loop stops early once the centroids stop moving. |
| 2 | `2-variance.py` | `variance(X, C)` returns the total intra-cluster variance: the sum of the squared distances from each point to its nearest centroid. |
| 3 | `3-optimum.py` | `optimum_k(X, kmin=1, kmax=None, iterations=1000)` runs K-means for every k from `kmin` to `kmax` and returns the results and, for each k, how much the variance dropped compared with `kmin` clusters (for the elbow method). |
| 4 | `4-initialize.py` | `initialize(X, k)` sets the starting values of a GMM: equal priors `pi`, means `m` from K-means, and identity covariance matrices `S`. |
| 5 | `5-pdf.py` | `pdf(X, m, S)` returns the probability density of a multivariate Gaussian at each point of `X`, with no loops. Values below `1e-300` are raised to `1e-300`. |
| 6 | `6-expectation.py` | `expectation(X, pi, m, S)` is the E-step of EM: it returns the posterior probability `g` of each point belonging to each cluster, and the total log likelihood `l`. |
| 7 | `7-maximization.py` | `maximization(X, g)` is the M-step of EM: it returns the priors, means and covariance matrices updated from the posteriors `g`. |
| 8 | `8-EM.py` | `expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False)` fits a GMM by alternating the two steps until the log likelihood changes by at most `tol`. With `verbose`, it prints the log likelihood every 10 iterations and after the last one. |
| 9 | `9-BIC.py` | `BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False)` fits a GMM for every k from `kmin` to `kmax` and returns the k with the lowest BIC, its `(pi, m, S)`, and the log likelihood and BIC of every k. |
| 10 | `10-kmeans.py` | `kmeans(X, k)` runs `sklearn.cluster.KMeans` and returns the centroids and the cluster index of each point. |
| 11 | `11-gmm.py` | `gmm(X, k)` fits `sklearn.mixture.GaussianMixture` and returns the priors, means, covariance matrices, the cluster index of each point and the BIC of the model. |
| 12 | `12-agglomerative.py` | `agglomerative(X, dist)` clusters `X` with Ward linkage, cutting the tree at the cophenetic distance `dist`. It displays the dendrogram with each cluster in its own color and returns the cluster index of each point. |

## Notes

- The functions in tasks 0 to 9 return `None` (one per return value) when
  an argument has the wrong type or shape, instead of raising an error.
- K-means and the GMM start from random positions, so call
  `np.random.seed` first to get the same results twice. Even then, a
  different random start can find the same clusters in a different order.
- The BIC is `p * ln(n) - 2 * l`, where `l` is the log likelihood and `p`
  the number of parameters: `k - 1` priors, `k * d` means and
  `k * d * (d + 1) / 2` covariance values (the matrices are symmetric, so
  only one triangle counts). Lower is better: the BIC rewards a better fit
  but penalizes extra clusters.
- The log likelihood of a GMM keeps rising as k grows, so it can't choose
  k on its own. The BIC usually has a clear minimum instead; on the
  example used for task 9, which mixes four Gaussians, it is at k = 4.
- `agglomerative` numbers its clusters from 1, as `scipy` does, not from 0.
