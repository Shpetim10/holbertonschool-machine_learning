#!/usr/bin/env python3
"""Evaluate the predictions of a tree-based classifier"""
from sklearn import metrics


def evaluate(true_labels, predicted_labels, class_names):
    """Build a classification report for a set of predictions.

    The report lists precision, recall, F1-score and support (number of true
    samples) for each class, followed by the accuracy and the macro and
    weighted averages. Looking at each class shows weak spots that the
    accuracy alone would hide.

    Args:
        true_labels (array-like): correct class labels, shape (n_samples,).
        predicted_labels (array-like): labels predicted by the classifier,
            in the same order as true_labels.
        class_names (array-like of str): display name of each class, in the
            sorted order of the labels.

    Returns:
        str: the formatted report, ready to be printed.
    """
    return metrics.classification_report(
        y_true=true_labels,
        y_pred=predicted_labels,
        target_names=class_names
        )
