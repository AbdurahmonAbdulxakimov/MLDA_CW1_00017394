# Model training page: train a model with chosen settings and evaluate it on the test set
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.metrics import (roc_auc_score, accuracy_score, precision_score, recall_score,
                             f1_score, ConfusionMatrixDisplay, RocCurveDisplay)

from helpers import load_data, split_data, train_model

st.title("Model training and evaluation")

data = load_data()
X_train, X_test, y_train, y_test = split_data(data)

# Let the user choose the model and its main hyperparameter
model_name = st.selectbox("Model", ["Logistic Regression", "K-Nearest Neighbors", "Random Forest"])

if model_name == "Logistic Regression":
    setting = st.select_slider("C (smaller = stronger regularisation)", options=[0.001, 0.01, 0.1, 1.0, 10.0], value=0.01)
elif model_name == "K-Nearest Neighbors":
    setting = st.select_slider("Number of neighbours", options=[5, 25, 51, 101, 201, 301], value=201)
else:
    setting = st.select_slider("Maximum tree depth", options=[5, 10, 20], value=20)

# Let the user choose the preprocessing
strategy = st.radio("Fill missing values with", ["median", "mean"], horizontal=True)
use_scaling = st.checkbox("Scale the features", value=True)

# Train the model and predict on the test set
model = train_model(model_name, setting, strategy, use_scaling)
proba = model.predict_proba(X_test)[:, 1]
pred = model.predict(X_test)

# Show the evaluation metrics
st.subheader("Results on the test set")
col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("AUC", f"{roc_auc_score(y_test, proba):.3f}")
col2.metric("Accuracy", f"{accuracy_score(y_test, pred):.3f}")
col3.metric("Precision", f"{precision_score(y_test, pred, zero_division=0):.3f}")
col4.metric("Recall", f"{recall_score(y_test, pred):.3f}")
col5.metric("Specificity", f"{recall_score(y_test, pred, pos_label=0):.3f}")
col6.metric("F1", f"{f1_score(y_test, pred, zero_division=0):.3f}")

# Compare with a baseline that always predicts "no offer"
baseline_accuracy = 1 - y_test.mean()
st.write(
    f"A baseline that always predicts 'no offer' is already {baseline_accuracy:.1%} accurate without finding "
    "a single offer, so accuracy alone is misleading. AUC, precision and recall show more."
)

# Draw the confusion matrix and the ROC curve
left, right = st.columns(2)

fig, ax = plt.subplots(figsize=(4, 4))
ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["No offer", "Offer"], cmap="Blues", ax=ax, colorbar=False)
ax.set_title("Confusion matrix")
left.pyplot(fig)

fig, ax = plt.subplots(figsize=(4, 4))
RocCurveDisplay.from_predictions(y_test, proba, ax=ax, name=model_name)
ax.plot([0, 1], [0, 1], linestyle="--", color="grey")
ax.set_title("ROC curve")
right.pyplot(fig)

# Show the most important features for the Random Forest
if model_name == "Random Forest":
    st.subheader("Top 10 features")
    importance = pd.Series(model.named_steps["model"].feature_importances_, index=X_train.columns)
    st.bar_chart(importance.sort_values(ascending=False).head(10))
