# Tree Models

Exercises on tree-based classifiers with `scikit-learn`. Tasks 0-2 build,
train and inspect a Decision Tree on the Wine dataset (178 samples, 13
features, 3 classes) bundled with `scikit-learn`. The mains use a fixed seed
(4000), so results are reproducible.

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

## Notes

- `train_tree` modifies the classifier it receives, so keep using the same
  `clf` object after calling it.
- Plot images are saved in the directory you run the mains from; `images/`
  holds saved examples.
