# Prediction page: enter one person's answers and get the chance of a job offer
import numpy as np
import pandas as pd
import streamlit as st

from helpers import load_data, train_model, FEATURES, TARGET

st.title("Predict a job offer")
st.write("Enter a person's situation to estimate the chance of a job offer in the next four months.")

data = load_data()

# Use the final model from the notebook (Random Forest with maximum depth 20)
model = train_model("Random Forest", 20)

# Start with empty values, so questions that do not apply are filled by the model pipeline
person = {feature: np.nan for feature in FEATURES}
for name in ["government", "private", "nonprofit", "family", "other"]:
    person["employer_" + name] = 0

# Ask about the current job
st.subheader("Current job")
employed = st.checkbox("Has a job now", value=True)
person["employed"] = int(employed)

if employed:
    employer = st.selectbox("Employer type", ["private", "government", "nonprofit", "family", "other"])
    person["employer_" + employer] = 1
    person["earnings"] = st.number_input("Yearly earnings (USD)", min_value=1000, max_value=1000000, value=55000, step=1000)
    person["tenure_years"] = st.number_input("Years in this job", min_value=0.0, max_value=60.0, value=5.0)
    person["sat_overall"] = st.slider("Overall job satisfaction (1 = very dissatisfied, 5 = very satisfied)", 1, 5, 4)
    person["promotion_chance"] = st.slider("Promotion opportunities (1 = very poor, 7 = very good)", 1, 7, 4)

# Ask about the job search
st.subheader("Job search")
searching = st.checkbox("Is looking for a job", value=False)
person["searching"] = int(searching)
person["search_hours"] = 0
person["n_search_methods"] = 0
person["had_interview"] = 0

if searching:
    person["search_hours"] = st.number_input("Hours spent searching in the last 7 days", min_value=0, max_value=168, value=5)
    person["n_search_methods"] = st.slider("Number of search methods used", 0, 13, 3)
    person["had_interview"] = int(st.checkbox("Had at least one interview in the last 4 weeks"))

# Ask about offers and expectations
st.subheader("Offers and expectations")
person["offers_received"] = st.slider("Job offers received in the last 4 months", 0, 10, 0)
person["expected_offer_chance"] = st.slider("Own guess: chance of an offer in the next 4 months (%)", 0, 100, 10)
person["reservation_wage"] = st.number_input("Lowest yearly pay the person would accept (USD)", min_value=5000, max_value=500000, value=60000, step=1000)

# Predict the chance of an offer for this person
chance = model.predict_proba(pd.DataFrame([person])[FEATURES])[0, 1] * 100
average = data[TARGET].mean() * 100

st.subheader("Result")
col1, col2 = st.columns(2)
col1.metric("Model score for this person", f"{chance:.0f} / 100")
col2.metric("Share of all people who got an offer", f"{average:.1f}%")

st.write(
    "A higher score means the model thinks an offer is more likely. The model was trained with balanced "
    "class weights, so the score is useful for comparing people but is higher than the real percentage chance."
)
