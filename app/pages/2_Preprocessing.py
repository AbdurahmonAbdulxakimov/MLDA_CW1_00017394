# Preprocessing page: missing values, filling method and scaling
import pandas as pd
import streamlit as st
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

from helpers import load_data, split_data, FEATURES

st.title("Preprocessing")

data = load_data()
X_train, X_test, y_train, y_test = split_data(data)

# Show the train and test sizes
st.subheader("Train and test split")
st.write("The data is split by person, so nobody is in both the train and the test set.")
col1, col2 = st.columns(2)
col1.metric("Train rows", f"{len(X_train):,}")
col2.metric("Test rows", f"{len(X_test):,}")

# Show the share of missing values in each feature
st.subheader("Missing values (%)")
st.write("Many values are missing because some questions are asked only to employed people or only to job seekers.")
st.bar_chart(X_train.isna().mean() * 100)

# Let the user choose how to fill missing values and whether to scale
st.subheader("Try the preprocessing choices")
feature = st.selectbox("Choose a feature", FEATURES, index=2)
strategy = st.radio("Fill missing values with", ["median", "mean", "most_frequent"])
use_scaling = st.checkbox("Scale the feature (StandardScaler)", value=True)

# Apply the chosen steps to the chosen feature (fitted on the train set only)
before = X_train[[feature]]
after = SimpleImputer(strategy=strategy).fit_transform(before)
if use_scaling:
    after = StandardScaler().fit_transform(after)
after = pd.DataFrame(after, columns=[feature])

# Compare the feature before and after preprocessing
comparison = pd.DataFrame({"Before": before[feature].describe(), "After": after[feature].describe()}).round(2)
comparison.loc["missing"] = [before[feature].isna().sum(), after[feature].isna().sum()]
st.dataframe(comparison)
