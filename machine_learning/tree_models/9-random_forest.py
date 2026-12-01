#!/usr/bin/env python3
"""Build an unfitted Random Forest classifier"""
from sklearn import ensemble


def random_forest(n_estimators, random_state):
    """Create an unfitted Random Forest classifier.

    A random forest trains many decision trees, each on a bootstrap sample
    of the data (drawn with replacement), and only looks at a random subset
    of the features at each split. Combining these different trees reduces
    the overfitting of a single one. All other parameters keep their
    defaults.

    Args:
        n_estimators (int): number of trees in the forest.
        random_state (int): seed for reproducibility. It controls both the
            bootstrap samples and the features tried at each split.

    Returns:
        sklearn.ensemble.RandomForestClassifier: the unfitted classifier.
    """
    return ensemble.RandomForestClassifier(n_estimators=n_estimators,
                                           random_state=random_state)
