#!/usr/bin/env python3
"""Build unfitted boosting classifiers to compare them"""

from sklearn import ensemble
import xgboost as xgb
import lightgbm as lgb


def compare_boosting_classifiers(name, n_estimators, random_state):
    """Create an unfitted boosting classifier chosen by name.

    Boosting trains trees one after another, each one correcting the errors
    of the ones before it. AdaBoost gives more weight to the samples that
    were misclassified. Gradient Boosting, XGBoost and LightGBM fit each new
    tree to the gradient of the loss. All other parameters keep each
    library's defaults.

    Args:
        name (str): 'adaboost', 'gradientboosting', 'xgboost' or
            'lightgbm'.
        n_estimators (int): number of boosting rounds.
        random_state (int): seed for reproducibility.

    Returns:
        The unfitted classifier of the requested library. verbose=-1 turns
        off the training logs of LightGBM.

    Raises:
        ValueError: if name is not one of the four supported values.
    """
    if name == 'adaboost':
        return ensemble.AdaBoostClassifier(
            n_estimators=n_estimators,
            random_state=random_state
        )
    if name == 'gradientboosting':
        return ensemble.GradientBoostingClassifier(
            n_estimators=n_estimators,
            random_state=random_state
        )
    if name == 'xgboost':
        return xgb.XGBClassifier(
            n_estimators=n_estimators,
            random_state=random_state
        )
    if name == 'lightgbm':
        return lgb.LGBMClassifier(
            n_estimators=n_estimators,
            random_state=random_state,
            verbose=-1
        )

    raise ValueError(f"Unknown model name '{name}'")
