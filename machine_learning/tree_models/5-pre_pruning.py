#!/usr/bin/env python3
"""Find pre-pruning parameters for a Decision Tree with a grid search"""
from sklearn import model_selection


def prepruning(X, y, clf):
    """Search for the best pre-pruning parameters of a Decision Tree.

    Pre-pruning limits how far a tree can grow while it is being trained.
    Every combination in the grid is scored with 5-fold cross-validation
    (the GridSearchCV default), using accuracy for a classifier. Only the
    data passed in is used, so the test set can stay unseen.

    Args:
        X (array-like): training features, shape (n_samples, n_features).
        y (array-like): training class labels, shape (n_samples,).
        clf (sklearn.tree.DecisionTreeClassifier): base classifier. Its
            parameters are kept unless the grid overrides them.

    Returns:
        dict: the best value of criterion, max_depth, min_samples_leaf and
            min_samples_split. clf itself is not fitted or modified.
    """
    # 2 criteria x 3 x 3 x 3 values = 54 combinations
    param_grid = {
        "criterion": ["gini", "entropy"],
        "max_depth": list(range(2, 5)),
        "min_samples_leaf": list(range(2, 5)),
        "min_samples_split": list(range(2, 5))
    }

    grid_search = model_selection.GridSearchCV(estimator=clf,
                                               param_grid=param_grid)

    # The search fits copies of clf, not the object passed in
    grid_search.fit(X, y)

    # If several combinations tie, the first one in the grid is returned
    return grid_search.best_params_
