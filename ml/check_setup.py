"""Quick check that our data science packages are installed and working."""

import sys

import joblib
import matplotlib
import numpy as np
import pandas as pd
import seaborn
import sklearn
import xgboost
from sklearn.linear_model import LogisticRegression

print("Python      :", sys.version.split()[0])
print("numpy       :", np.__version__)
print("pandas      :", pd.__version__)
print("matplotlib  :", matplotlib.__version__)
print("seaborn     :", seaborn.__version__)
print("scikit-learn:", sklearn.__version__)
print("xgboost     :", xgboost.__version__)
print("joblib      :", joblib.__version__)

# Tiny sanity test: train a model on made-up data.
rng = np.random.default_rng(42)
X = rng.normal(size=(200, 3))
y = (X[:, 0] + X[:, 1] > 0).astype(int)

model = LogisticRegression().fit(X, y)
print("Toy model accuracy:", round(model.score(X, y), 2))
print("Setup check passed.")
