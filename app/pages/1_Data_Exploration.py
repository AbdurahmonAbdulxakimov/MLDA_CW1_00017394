# Data exploration page: tables and charts of the prepared data
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from helpers import load_data, FEATURES, TARGET, COLUMN_INFO

st.title("Data exploration")

data = load_data()

# Show what each column means
st.subheader("What each column means")
st.table(pd.DataFrame({"Meaning": COLUMN_INFO}))

# Show the first rows of the data
st.subheader("First rows")
st.dataframe(data.head(20))

# Show the summary statistics
st.subheader("Summary statistics")
st.dataframe(data[FEATURES + [TARGET]].describe().T.round(2))

# Plot the distribution of the feature chosen by the user
st.subheader("Distribution of one feature")
feature = st.selectbox("Choose a feature", FEATURES)

fig, ax = plt.subplots(figsize=(7, 3))
values = data[feature].dropna()
ax.hist(values[values <= values.quantile(0.99)], bins=30)
ax.set_xlabel(feature)
ax.set_ylabel("Number of rows")
st.pyplot(fig)

# Compare the chosen feature for people with and without an offer
st.subheader("Average value by result")
averages = data.groupby(TARGET)[feature].mean()
averages.index = ["No offer", "Got an offer"]
st.bar_chart(averages)

# Draw the correlation matrix
st.subheader("Correlation matrix")
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(data[FEATURES + [TARGET]].corr(), cmap="coolwarm", center=0, ax=ax)
st.pyplot(fig)
