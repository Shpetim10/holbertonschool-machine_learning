#!/usr/bin/env python3
"""Get the feature importances of a trained Random Forest"""

import numpy as np


def feature_importance(rf):
    """Get the importance of each feature and the order to rank them.

    The importance of a feature is how much the splits using it reduce
    impurity, averaged over all the trees. The values add up to 1. They come
    from the training data only, so a high value does not prove that the
    feature helps on unseen data.

    Args:
        rf (sklearn.ensemble.RandomForestClassifier): fitted forest.

    Returns:
        tuple: two NumPy arrays of shape (n_features,):
            - importances: one value per feature, in column order.
            - indices: feature indices from least to most important.
    """
    importances = rf.feature_importances_
    indices = np.argsort(importances)

    return importances, indices
