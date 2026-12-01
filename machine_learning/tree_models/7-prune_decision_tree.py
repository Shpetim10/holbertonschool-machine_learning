#!/usr/bin/env python3
"""Prune Decision Trees with several ccp_alpha values and score them"""


from sklearn import tree
train_tree = __import__('1-train').train_tree


def prune_and_evaluate_trees(X_train, y_train, X_test, y_test,
                             ccp_alphas, random_state,
                             min_samples_leaf, min_samples_split):
    """Train one Decision Tree per ccp_alpha and score each of them.

    The trees differ only in ccp_alpha, so comparing their scores shows how
    much pruning affects the fit on the training data and on unseen data.

    Args:
        X_train (array-like): training features, shape (n_train, n_features).
        y_train (array-like): training class labels, shape (n_train,).
        X_test (array-like): test features, shape (n_test, n_features).
        y_test (array-like): test class labels, shape (n_test,).
        ccp_alphas (array-like of float): pruning penalties to try, such as
            the ones returned by get_pruning_path.
        random_state (int): seed for reproducibility.
        min_samples_leaf (int or float): minimum number of samples each leaf
            must keep.
        min_samples_split (int or float): minimum number of samples a node
            needs before it can be split.

    Returns:
        tuple: three lists in the same order as ccp_alphas:
            - clfs: one classifier per alpha.
            - train_scores: accuracy of each one on the training data.
            - test_scores: accuracy of each one on the test data.
    """
    clfs = []
    train_scores = []
    test_scores = []

    for ccp_alpha in ccp_alphas:
        clf = tree.DecisionTreeClassifier(
            random_state=random_state,
            ccp_alpha=ccp_alpha,
            min_samples_leaf=min_samples_leaf,
            min_samples_split=min_samples_split
        )
        train_tree(clf, X_train, y_train)
        clfs.append(clf)
        train_scores.append(clf.score(X_train, y_train))
        test_scores.append(clf.score(X_test, y_test))

    return clfs, train_scores, test_scores
