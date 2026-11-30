#!/usr/bin/env python3
"""Train a tree-based classifier"""


def train_tree(clf, X, y):
    """Fit a classifier on the training data.

    Args:
        clf: unfitted Scikit-learn classifier, such as the one returned by
            build_decision_tree.
        X (array-like): training features, shape (n_samples, n_features).
        y (array-like): training class labels, shape (n_samples,).

    Returns:
        None: clf is fitted in place, so the caller keeps using the same
            object.
    """
    clf.fit(X, y)
