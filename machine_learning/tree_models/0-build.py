#!/usr/bin/env python3
"""Build an unfitted Decision Tree classifier"""
from sklearn import tree


def build_decision_tree(min_samples_leaf, min_samples_split, random_state):
    """Create an unfitted Decision Tree classifier.

    The two sample limits stop the tree from growing branches that only fit
    a few training samples, which reduces overfitting. All other parameters
    keep their defaults (Gini impurity, no maximum depth).

    Args:
        min_samples_leaf (int or float): minimum number of samples each leaf
            must keep. A split is only allowed if both children respect it.
        min_samples_split (int or float): minimum number of samples a node
            needs before it can be split.
        random_state (int): seed for reproducibility. It decides which split
            is chosen when several are equally good.

    Returns:
        sklearn.tree.DecisionTreeClassifier: the unfitted classifier.
    """
    return tree.DecisionTreeClassifier(
        min_samples_leaf=min_samples_leaf,
        min_samples_split=min_samples_split,
        random_state=random_state
    )
