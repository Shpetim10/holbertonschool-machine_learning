#!/usr/bin/env python3
""""""
from sklearn import tree


def draw(clf, feature_names, class_names):
    """"""
    print(
        tree.export_text(clf,
                         feature_names=feature_names,
                         class_names=class_names)
        )
