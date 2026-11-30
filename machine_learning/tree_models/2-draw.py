#!/usr/bin/env python3
"""Print the rules of a trained Decision Tree as text"""
from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print a text diagram of a fitted Decision Tree.

    Each indentation level is one level deeper in the tree. Internal nodes
    show the condition on a feature, and leaves show the predicted class.

    Args:
        clf (sklearn.tree.DecisionTreeClassifier): fitted classifier.
        feature_names (array-like of str): one name per feature, in the same
            order as the columns used for training.
        class_names (array-like of str): one name per class, in the same
            order as clf.classes_.

    Returns:
        None: the diagram is printed to standard output.
    """
    # export_text only builds the string, so it has to be printed
    print(
        tree.export_text(clf,
                         feature_names=feature_names,
                         class_names=class_names)
    )
