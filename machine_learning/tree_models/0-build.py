#!/usr/bin/env python3
""""""
from sklearn import tree


def build_decision_tree(min_samples_leaf, min_samples_split, random_state):
    """"""
    return tree.DecisionTreeClassifier(
        min_samples_leaf=min_samples_leaf,
        min_samples_split=min_samples_split,
        random_state=random_state
    )
