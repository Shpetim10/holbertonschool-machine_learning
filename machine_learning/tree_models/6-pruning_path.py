#!/usr/bin/env python3
"""Compute the cost-complexity pruning path of a Decision Tree"""


def get_pruning_path(clf, X, y):
    """Compute the effective alphas and impurities of the pruning path.

    Cost-complexity pruning is a form of post-pruning: a full tree is grown,
    then the branch that adds the least value for its size (the weakest
    link) is removed, again and again, until only the root is left. Each
    effective alpha is the ccp_alpha value at which one of these steps
    happens. A larger ccp_alpha therefore gives a smaller tree.

    Args:
        clf (sklearn.tree.DecisionTreeClassifier): classifier whose
            parameters are used to grow the tree. It does not need to be
            fitted, and this call does not fit it.
        X (array-like): training features, shape (n_samples, n_features).
        y (array-like): training class labels, shape (n_samples,).

    Returns:
        tuple: two NumPy arrays of the same length:
            - ccp_alphas: effective alphas in increasing order.
            - impurities: total impurity of the leaves for each alpha,
              weighted by the share of samples in each leaf.
    """
    path = clf.cost_complexity_pruning_path(X, y)
    # The last alpha is the one that prunes the tree down to its root
    return path["ccp_alphas"], path["impurities"]
