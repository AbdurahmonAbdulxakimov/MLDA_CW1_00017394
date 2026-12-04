# Shared functions used by all pages of the app
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

DATA_PATH = Path(__file__).parent.parent / "data" / "processed" / "model_data.csv"

TARGET = "got_offer"

FEATURES = ["employed", "tenure_years", "earnings", "n_benefits",
            "sat_pay", "sat_benefits", "skill_fit", "promotion_chance", "sat_overall",
            "searching", "search_hours", "n_search_methods", "had_interview",
            "reservation_wage", "offers_received", "expected_offer_chance", "chance_same_employer",
            "employer_government", "employer_private", "employer_nonprofit", "employer_family", "employer_other"]

# Short meaning of each column, shown in the app
COLUMN_INFO = {
    "employed": "Has a job now (1 = yes, 0 = no)",
    "tenure_years": "Years in the current job",
    "earnings": "Yearly pay before taxes at the current job (US dollars)",
    "n_benefits": "Number of benefits the employer provides (0 to 10)",
    "sat_pay": "Satisfaction with pay (1 = very dissatisfied, 5 = very satisfied)",
    "sat_benefits": "Satisfaction with benefits, leave and flexible hours (1 to 5)",
    "skill_fit": "How well the job fits the person's skills (1 = very poor, 7 = very good)",
    "promotion_chance": "Promotion opportunities in the next three years (1 = very poor, 7 = very good)",
    "sat_overall": "Overall job satisfaction (1 = very dissatisfied, 5 = very satisfied)",
    "searching": "Looked for work in the last 4 weeks (1 = yes, 0 = no)",
    "search_hours": "Hours spent on job search in the last 7 days",
    "n_search_methods": "Number of job search methods used (0 to 13)",
    "had_interview": "Had at least one job interview in the last 4 weeks (1 = yes, 0 = no)",
    "reservation_wage": "Lowest yearly pay the person would accept for a new job (US dollars)",
    "offers_received": "Job offers received in the last 4 months (0 to 9, 10 = ten or more)",
    "expected_offer_chance": "Own chance of a job offer in the next 4 months (0 to 100 %)",
    "chance_same_employer": "Own chance of working for the same employer in 4 months (0 to 100 %)",
    "employer_government": "Works for the government (1 = yes, 0 = no)",
    "employer_private": "Works for a private company (1 = yes, 0 = no)",
    "employer_nonprofit": "Works for a non-profit organisation (1 = yes, 0 = no)",
    "employer_family": "Works in a family business (1 = yes, 0 = no)",
    "employer_other": "Works for another type of employer (1 = yes, 0 = no)",
    "got_offer": "TARGET: reported at least one job offer at the next survey, 4 months later (1 = yes, 0 = no)",
}


# Load the prepared table created by the notebook
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


# Split the data into train and test by person (the same split as in the notebook)
def split_data(data):
    X = data[FEATURES]
    y = data[TARGET]
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(splitter.split(X, y, data["userid"]))
    return X.iloc[train_idx], X.iloc[test_idx], y.iloc[train_idx], y.iloc[test_idx]


# Build and train a model pipeline with the chosen settings
@st.cache_resource
def train_model(model_name, setting, impute_strategy="median", use_scaling=True):
    data = load_data()
    X_train, X_test, y_train, y_test = split_data(data)

    if model_name == "Logistic Regression":
        model = LogisticRegression(C=setting, max_iter=1000, class_weight="balanced")
    elif model_name == "K-Nearest Neighbors":
        model = KNeighborsClassifier(n_neighbors=setting)
    else:
        model = RandomForestClassifier(n_estimators=200, max_depth=setting, min_samples_leaf=20,
                                       class_weight="balanced", random_state=42, n_jobs=-1)

    steps = [("impute", SimpleImputer(strategy=impute_strategy))]
    if use_scaling:
        steps.append(("scale", StandardScaler()))
    steps.append(("model", model))

    pipeline = Pipeline(steps)
    pipeline.fit(X_train, y_train)
    return pipeline
