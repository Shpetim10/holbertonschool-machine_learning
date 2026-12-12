# Holberton School — Machine Learning

This repository contains my projects, exercises, and learning journey
throughout the Machine Learning program at Holberton School.

Every project is a folder of small Python 3 scripts. Each exercise is a single
file with a function (or a short script) that solves one problem, plus a
`N-main.py` file that runs it so the result can be checked.

---

## Repository map

```
.
├── math/                      Maths foundations for machine learning
│   ├── linear_algebra/        Vectors, matrices, slicing, NumPy
│   ├── plotting/              Charts and graphs with Matplotlib
│   └── probability/           Probability distributions from scratch
│
├── pipeline/                  Getting data ready for models
│   ├── apis/                  Fetching data from REST APIs with requests
│   └── pandas/                Loading, cleaning, reshaping data with pandas
│
├── data_analysis/             Collecting, cleaning and preparing data
│   ├── web_scraping/          Scraping pages with requests, BeautifulSoup, Selenium
│   └── data_preparation_visualization/  Cleaning, plotting, testing and encoding churn data
│
├── machine_learning/          Training and evaluating models
│   ├── linear_models/         Regression, SHAP, logistic regression and SVM
│   ├── tree_models/           Decision Trees, random forests and boosting
│   └── unsupervised_learning/ Standardization, PCA and clustering
│
└── unsupervised_learning/     Finding structure in unlabeled data
    └── clustering/            K-means, Gaussian Mixture Models, EM and BIC
```

| Folder | What you learn | Main tools |
| --- | --- | --- |
| [`math/linear_algebra/`](math/linear_algebra/) | How matrices work: shape, transpose, add, concatenate, multiply, slice | pure Python, NumPy |
| [`math/plotting/`](math/plotting/) | How to draw line, scatter, log-scale, histogram, subplot and stacked-bar charts, plus advanced gradient and 3D PCA plots | Matplotlib, NumPy |
| [`math/probability/`](math/probability/) | How probability distributions work: Poisson, Exponential, Normal and Binomial classes with their PMF/PDF and CDF, written without libraries | pure Python |
| [`pipeline/apis/`](pipeline/apis/) | How to fetch data from REST APIs: paginated results, linked resources, HTTP status codes and rate limits | requests |
| [`pipeline/pandas/`](pipeline/pandas/) | How to turn raw Bitcoin price data into clean, analysable tables | pandas, Matplotlib |
| [`data_analysis/web_scraping/`](data_analysis/web_scraping/) | How to scrape a website: fetch HTML, parse it with CSS selectors, follow pagination, use a JSON API, read JSON-LD, log in with a session, and drive headless Chrome for product pages and infinite scroll | requests, BeautifulSoup, Selenium |
| [`data_analysis/data_preparation_visualization/`](data_analysis/data_preparation_visualization/) | How to prepare the Telco churn dataset for modeling: clean it, plot it, test features against churn (chi-square, Welch t-test), engineer and encode features, scale and split | pandas, SciPy, Matplotlib, seaborn, scikit-learn |
| [`machine_learning/linear_models/`](machine_learning/linear_models/) | How linear models work: linear, Ridge and Lasso regression, evaluation metrics, SHAP explanations, logistic regression and SVM | NumPy, scikit-learn, SHAP, Matplotlib |
| [`machine_learning/tree_models/`](machine_learning/tree_models/) | How tree-based classifiers work: build, train, read, evaluate and prune a Decision Tree, then use random forests, feature importances and boosting | scikit-learn, XGBoost, LightGBM, Matplotlib |
| [`machine_learning/unsupervised_learning/`](machine_learning/unsupervised_learning/) | How to find structure in unlabeled data: standardize features, reduce dimensions with PCA, and cluster with K-Means and agglomerative clustering | scikit-learn, NumPy |
| [`unsupervised_learning/clustering/`](unsupervised_learning/clustering/) | How clustering works inside: K-means and the elbow method, Gaussian Mixture Models fitted with the EM algorithm, and choosing the number of clusters with the BIC, all from scratch, then the same with libraries plus agglomerative clustering | NumPy, scikit-learn, SciPy, Matplotlib |

Each folder has its own `README.md` with a file-by-file guide.

---

## How the projects fit together

```
   math/linear_algebra          math/plotting             pipeline/pandas
 ┌─────────────────────┐    ┌─────────────────────┐    ┌─────────────────────┐
 │ numbers in matrices │ -> │ see numbers as      │ -> │ real, messy data    │
 │ (NumPy arrays)      │    │ pictures (charts)   │    │ cleaned into tables │
 └─────────────────────┘    └─────────────────────┘    └──────────┬──────────┘
                                                                  │
                                              ready to be fed to ML models
```

1. **Linear algebra** gives the language of ML: data is stored in vectors and
   matrices.
2. **Plotting** makes that data visible, so patterns and mistakes are easy to
   spot.
3. **Pipeline / apis** collects real-world data from web APIs (SWAPI and
   GitHub), following pagination and handling errors and rate limits.
4. **Pipeline / pandas** handles real-world data: loading files, fixing missing
   values and reshaping tables before any model sees them.
5. **Data analysis / web_scraping** collects data from websites that have no
   API: it fetches pages (with a headless browser when JavaScript builds
   them), parses the HTML and returns clean lists of records.

---

## Getting started

```bash
# Clone and enter the repository
git clone <repository-url>
cd holbertonschool-projects-intranet

# Install the libraries used across the projects
pip install numpy matplotlib pandas requests beautifulsoup4 selenium \
    scikit-learn scipy xgboost lightgbm

# Run an exercise through its main file
cd math/linear_algebra
./2-main.py
```

Scripts start with `#!/usr/bin/env python3`, so they are executable
(`chmod +x file.py` if needed). Files whose names start with a digit cannot be
imported with a normal `import`, so the main files use
`__import__('2-size_me_please')` instead.

## Conventions

- Python 3, checked with `pycodestyle` (79 characters per line max)
- Every module and function has a docstring
- Folders are named `<topic>/<project>` and exercises are numbered `0-`, `1-`, …
- Large data files (`*.csv`) are not tracked by Git; see
  [`pipeline/pandas/`](pipeline/pandas/) for where to put them
