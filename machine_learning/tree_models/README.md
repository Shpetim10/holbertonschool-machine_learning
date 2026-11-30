# Tree Models

Exercises on tree-based classifiers with `scikit-learn`, using the Wine
dataset (178 samples, 13 features, 3 classes) bundled with it. Tasks 0-2
build, train and inspect a Decision Tree. Tasks 4-6 evaluate it and look at
two ways of pruning it. The mains use a fixed seed (4000), so results are
reproducible.

## Quick start

```bash
pip install numpy scikit-learn matplotlib
cd machine_learning/tree_models
./0-main.py   # every N-main.py runs the matching task
```

Each task is a pair: `N-name.py` holds the solution and `N-main.py` is a
script that imports it (with `__import__`, because the file names start with
a digit) and shows the result.

## Decision Tree basics (tasks 0-2)

| Task | File | What it does |
| --- | --- | --- |
| 0 | `0-build.py` | `build_decision_tree(min_samples_leaf, min_samples_split, random_state)` returns an unfitted `DecisionTreeClassifier`. |
| 1 | `1-train.py` | `train_tree(clf, X, y)` fits the classifier in place and returns nothing. |
| 2 | `2-draw.py` | `draw(clf, feature_names, class_names)` prints the rules of a fitted tree as text. |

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

## Notes

- `train_tree` modifies the classifier it receives, so keep using the same
  `clf` object after calling it.
- `prepruning` and `get_pruning_path` leave `clf` unfitted: train a
  classifier before predicting with it.
- Plot images are saved in the directory you run the mains from; `images/`
  holds saved examples.
