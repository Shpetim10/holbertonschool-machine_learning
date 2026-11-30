#!/usr/bin/env python3
"""Generate predictions from a trained tree-based classifier"""


def generate_predictions(clf, X):
    """
    Generates predictions from a trained Scikit-learn classifier.

    Args:
        clf: a trained Scikit-learn classifier instance
        X: feature matrix (NumPy array or pandas DataFrame)

    Returns:
        A NumPy array containing the predicted class labels for the
        input samples.
    """
    return clf.predict(X)
