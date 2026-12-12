#!/usr/bin/env python3
"""Reduce the dimensions of a dataset with PCA"""
from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Project X onto its first principal components.

    PCA finds the orthogonal directions along which the data varies the
    most and keeps the n_components strongest ones. Each sample is centered
    (the column means are subtracted) and expressed in these new axes, so
    the first column of the result carries the most variance, the second
    column the next most, and so on. X should be standardized first,
    otherwise features with large units dominate the components.

    Args:
        X (array-like of shape (n_samples, n_features)): the data to reduce.
        n_components (int, float or None): number of components to keep.
            An int keeps exactly that many (at most min(n_samples,
            n_features)). A float between 0 and 1 keeps as many as needed
            to explain that fraction of the variance. None keeps them all.
        random_state (int): seed for reproducibility. It is only used when
            scikit-learn picks a randomized solver (large datasets).

    Returns:
        tuple (X_pca, pca):
            numpy.ndarray of shape (n_samples, n_components): the data in
                the principal component space.
            sklearn.decomposition.PCA: the fitted PCA instance, to project
                new data (such as cluster centroids) with pca.transform.
    """
    pca = decomposition.PCA(n_components=n_components,
                            random_state=random_state)
    X_pca = pca.fit_transform(X)
    return X_pca, pca
