# Tree Models

Exercises on tree-based classifiers with `scikit-learn`, using the Wine
dataset (178 samples, 13 features, 3 classes) bundled with it. Tasks 0-3
build, train, inspect and use a Decision Tree. Tasks 4-8 evaluate it and
prune it. Tasks 9-11 move on to ensembles: random forests and boosting. The
mains use a fixed seed (4000), so the scores are reproducible.

## Quick start

```bash
pip install numpy scikit-learn matplotlib xgboost lightgbm
cd machine_learning/tree_models
./0-main.py   # every N-main.py runs the matching task
```

Each task is a pair: `N-name.py` holds the solution and `N-main.py` is a
script that imports it (with `__import__`, because the file names start with
a digit) and shows the result.

`xgboost` and `lightgbm` are only needed for task 11. On macOS they may also
need the OpenMP library (`brew install libomp`).

## Decision Tree basics (tasks 0-3)

| Task | File | What it does |
| --- | --- | --- |
| 0 | `0-build.py` | `build_decision_tree(min_samples_leaf, min_samples_split, random_state)` returns an unfitted `DecisionTreeClassifier`. |
| 1 | `1-train.py` | `train_tree(clf, X, y)` fits the classifier in place and returns nothing. |
| 2 | `2-draw.py` | `draw(clf, feature_names, class_names)` prints the rules of a fitted tree as text. |
| 3 | `3-generate_predictions.py` | `generate_predictions(clf, X)` returns the class predicted by a fitted classifier for each sample. |

Results from the mains (`min_samples_leaf=2`, `min_samples_split=3`, 80% of
the data used for training):

- **Task 0**: prints the classifier and all its parameters. Apart from the
  three arguments, they are the defaults (Gini impurity, no maximum depth).
- **Task 1**: plots the tree trained on 142 samples, saves it to
  `trained_decision_tree.png` and shows it. The first split is
  `proline <= 755`. The tree has 7 leaves and a depth of 4. Two leaves stay
  mixed: each has only 2 samples of different classes, too few to split with
  `min_samples_split=3`.
- **Task 2**: prints the same tree as text. It only needs 5 of the 13
  features: `proline`, `color_intensity`, `flavanoids`, `total_phenols` and
  `ash`.
- **Task 3**: prints each prediction next to the true label for the 36 test
  samples. 27 are correct. 7 of the 9 mistakes are `class_1` wines.

![Trained decision tree](images/trained_decision_tree.png)

## Evaluation and pruning (tasks 4-6)

| Task | File | What it does |
| --- | --- | --- |
| 4 | `4-evaluate.py` | `evaluate(true_labels, predicted_labels, class_names)` returns a classification report as a string. |
| 5 | `5-pre_pruning.py` | `prepruning(X, y, clf)` runs a grid search and returns the best pre-pruning parameters as a dictionary. |
| 6 | `6-pruning_path.py` | `get_pruning_path(clf, X, y)` returns the effective alphas and total leaf impurities of cost-complexity pruning. |

The mains train on 142 samples and keep the other 36 for testing. The numbers
below come from `scikit-learn` 1.9.1.

### Task 4: evaluation

The tree from task 0 reaches **75% accuracy** on the test set:

| Class | Precision | Recall | F1-score | Support |
| --- | --- | --- | --- | --- |
| `class_0` | 0.58 | 0.88 | 0.70 | 8 |
| `class_1` | 0.88 | 0.67 | 0.76 | 21 |
| `class_2` | 0.75 | 0.86 | 0.80 | 7 |

`class_1` has the lowest recall: a third of its samples are predicted as
another class. This also explains the low precision of `class_0`.

### Task 5: pre-pruning

Pre-pruning stops the tree from growing too far during training. The grid
has 54 combinations, each scored with 5-fold cross-validation on the
training data:

| Parameter | Values tried | Best |
| --- | --- | --- |
| `criterion` | `gini`, `entropy` | `gini` |
| `max_depth` | 2, 3, 4 | 4 |
| `min_samples_leaf` | 2, 3, 4 | 3 |
| `min_samples_split` | 2, 3, 4 | 2 |

`5-main.py` trains a new tree with these values. Test accuracy goes from
**75% to 83%**, and the macro average F1-score from 0.75 to 0.82.

Keep in mind:

- Six combinations tie for the best cross-validation score (about 0.915), and
  `GridSearchCV` returns the first of them.
- The test set is small: the 8-point gain is 3 more correct samples out of
  36.

### Task 6: cost-complexity pruning path

Post-pruning grows the full tree first, then removes its weakest branches.
`ccp_alpha` is the penalty for each leaf: the higher it is, the more gets
pruned. `6-main.py` computes the path on the training data and plots
impurity against alpha:

| Effective alpha | Total leaf impurity |
| --- | --- |
| 0.0000 | 0.0141 |
| 0.0047 | 0.0188 |
| 0.0050 | 0.0238 |
| 0.0650 | 0.0888 |
| 0.0724 | 0.1612 |
| 0.2183 | 0.3795 |
| 0.2841 | 0.6637 |

The first row is the unpruned tree and the last is the root alone. Impurity
rises slowly for the first small alphas and much faster for the last two,
which remove the most useful splits. These are training impurities, so they
cannot tell which alpha generalizes best.

## Pruned trees (tasks 7-8)

| Task | File | What it does |
| --- | --- | --- |
| 7 | `7-prune_decision_tree.py` | `prune_and_evaluate_trees(X_train, y_train, X_test, y_test, ccp_alphas, random_state, min_samples_leaf, min_samples_split)` trains one tree per alpha and returns the classifiers, training scores and test scores. |
| 8 | `8-best_ccp_alpha.py` | `get_best_alpha(clfs, train_scores, test_scores, ccp_alphas)` returns the best alpha and its classifier. |

### Task 7: accuracy for each alpha

`7-main.py` trains one tree for each alpha of the task 6 path and plots both
accuracies against alpha:

| `ccp_alpha` | Leaves | Depth | Train accuracy | Test accuracy |
| --- | --- | --- | --- | --- |
| 0.0000 | 7 | 4 | 98.6% | 75.0% |
| 0.0047 | 6 | 4 | 98.6% | 77.8% |
| 0.0050 | 5 | 3 | 98.6% | 83.3% |
| 0.0650 | 4 | 3 | 95.1% | 83.3% |
| 0.0724 | 3 | 2 | 90.8% | 72.2% |
| 0.2183 | 2 | 1 | 69.7% | 69.4% |
| 0.2841 | 1 | 0 | 35.9% | 22.2% |

Light pruning improves test accuracy: the unpruned tree overfits. With too
much pruning both scores drop, so the tree underfits.

### Task 8: best alpha

The trees are ranked by:

1. highest test accuracy;
2. then the smallest gap between training and test accuracy;
3. then the largest alpha, which gives the simpler tree.

Two alphas share the best test accuracy (83.3%). `0.0650` wins because its
gap is smaller (11.7 points against 15.3). Its tree has 4 leaves instead
of 7:

| Class | Precision | Recall | F1-score | Support |
| --- | --- | --- | --- | --- |
| `class_0` | 0.64 | 0.88 | 0.74 | 8 |
| `class_1` | 0.94 | 0.81 | 0.87 | 21 |
| `class_2` | 0.86 | 0.86 | 0.86 | 7 |

Keep in mind: the alpha is chosen with the test set, so 83% is an optimistic
estimate for new data. A fair estimate needs a separate validation set, or
cross-validation on the training data, as in task 5.

## Ensemble methods (tasks 9-11)

An ensemble combines many trees into one model.

| Task | File | What it does |
| --- | --- | --- |
| 9 | `9-random_forest.py` | `random_forest(n_estimators, random_state)` returns an unfitted `RandomForestClassifier`. |
| 10 | `10-feature_importance.py` | `feature_importance(rf)` returns the importances of a fitted forest and the feature indices sorted from least to most important. |
| 11 | `11-boosting.py` | `compare_boosting_classifiers(name, n_estimators, random_state)` returns an unfitted `adaboost`, `gradientboosting`, `xgboost` or `lightgbm` classifier. |

The mains use 20 trees (or boosting rounds) and the same train/test split.

### Task 9: random forest

Each tree learns from a bootstrap sample and tries 3 random features (the
square root of 13) at each split. The forest reaches **94% accuracy** (34 of
36), compared with 75% for the single unpruned tree and 83% for the pruned
ones:

| Class | Precision | Recall | F1-score | Support |
| --- | --- | --- | --- | --- |
| `class_0` | 0.89 | 1.00 | 0.94 | 8 |
| `class_1` | 1.00 | 0.90 | 0.95 | 21 |
| `class_2` | 0.88 | 1.00 | 0.93 | 7 |

### Task 10: feature importances

`10-main.py` plots all 13 importances as horizontal bars. The top five are:

| Feature | Importance |
| --- | --- |
| `proline` | 0.264 |
| `color_intensity` | 0.155 |
| `flavanoids` | 0.108 |
| `hue` | 0.104 |
| `od280/od315_of_diluted_wines` and `total_phenols` (tie) | 0.078 |

`nonflavanoid_phenols` is last (0.006). The top three are also among the 5
features used by the single tree of task 2. These values are impurity-based
and come from the training data, and correlated features share their
importance.

### Task 11: boosting classifiers

`11-main.py` compares the test accuracy and the average training time over
500 runs, with one bar chart for each:

| Model | Test accuracy | Correct (of 36) |
| --- | --- | --- |
| `xgboost` | 91.7% | 33 |
| `lightgbm` | 91.7% | 33 |
| `adaboost` | 88.9% | 32 |
| `gradientboosting` | 77.8% | 28 |

These results use `xgboost` 3.4.1 and `lightgbm` 4.7.0. Training times
depend on the machine. In a shorter test (20 runs, on macOS), `adaboost` was
the fastest (about 8 ms), then `gradientboosting` (16 ms), while `xgboost`
and `lightgbm` took about 55-60 ms. This dataset is too small to show how
they compare on large data. All models use 20 rounds with default settings,
so this is not a comparison of tuned models.

## Notes

- `train_tree` modifies the classifier it receives, so keep using the same
  `clf` object after calling it.
- `prepruning` and `get_pruning_path` leave `clf` unfitted: train a
  classifier before predicting with it.
- `prune_and_evaluate_trees` uses `train_tree` from task 1.
- Only `1-main.py` saves its plot, in the directory you run it from. The
  other plots are only shown. `images/` holds saved examples.
