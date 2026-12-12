#!/usr/bin/env python3
"""Group a dataset with agglomerative hierarchical clustering"""
from sklearn import cluster
from sklearn import metrics
Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state, n_components,
                             use_pca_data=True):
    """Cluster X bottom-up with Ward linkage, optionally after PCA.

    Agglomerative clustering starts with every sample in its own cluster
    and repeatedly merges the two closest clusters until n_clusters are
    left. Ward linkage merges the pair that increases the total
    within-cluster variance the least, which gives compact clusters of
    similar size. The result does not depend on any random start, so
    random_state only affects the PCA step.

    Args:
        X (numpy.ndarray of shape (n_samples, n_features)): the data,
            ideally standardized.
        n_clusters (int): number of clusters to form.
        random_state (int): seed passed to PCA for reproducibility.
        n_components (int): number of PCA components to keep, used only
            when use_pca_data is True.
        use_pca_data (bool): if True, cluster the PCA-reduced data,
            otherwise cluster X as it is.

    Returns:
        tuple (model, X_used, score):
            sklearn.cluster.AgglomerativeClustering: the fitted model. Its
                labels_ attribute holds the cluster of each sample.
            numpy.ndarray: the data the model was fitted on, of shape
                (n_samples, n_components) with PCA, otherwise X.
            float or None: the silhouette score of the clustering, or None
                when n_clusters is 1, since the score needs 2 clusters.
    """
    if use_pca_data:
        X_used, _ = Apply_PCA(X, n_components, random_state)
    else:
        X_used = X

    model = cluster.AgglomerativeClustering(n_clusters=n_clusters,
                                            linkage='ward')
    model.fit(X_used)

    score = None
    if n_clusters > 1:
        score = float(metrics.silhouette_score(X_used, model.labels_))
    return model, X_used, score
