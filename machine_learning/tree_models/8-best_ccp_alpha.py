#!/usr/bin/env python3
"""Select the best pruned Decision Tree and its ccp_alpha"""


def get_best_alpha(clfs, train_scores, test_scores, ccp_alphas):
    """Pick the best tree among trees pruned with different alphas.

    The trees are compared on these criteria, each one only used to break a
    tie on the one before:
        1. highest test accuracy;
        2. smallest gap between training and test accuracy, a sign of less
           overfitting;
        3. largest ccp_alpha, which prunes more and gives a simpler tree.

    All four arguments must be in the same order, one item per tree.

    Args:
        clfs (list): trained classifiers.
        train_scores (list of float): training accuracy of each classifier.
        test_scores (list of float): test accuracy of each classifier.
        ccp_alphas (array-like of float): pruning penalty of each classifier.

    Returns:
        tuple: the best ccp_alpha and the classifier trained with it.
    """
    best_idx = max(
        range(len(clfs)),
        key=lambda i: (
            test_scores[i],
            -abs(train_scores[i] - test_scores[i]),
            ccp_alphas[i]
        )
    )

    return ccp_alphas[best_idx], clfs[best_idx]
