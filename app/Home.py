# Home page: short description of the project and the main numbers
import streamlit as st

from helpers import load_data, TARGET

st.set_page_config(page_title="Job offer prediction")

st.title("Will a person get a job offer in the next four months?")

st.write(
    "This app uses the New York Fed Survey of Consumer Expectations (Labor Market Survey). "
    "Each row is one person at one survey, and the target shows if the person reported "
    "at least one job offer at the next survey, four months later."
)

data = load_data()

# Show the main numbers of the dataset
col1, col2, col3, col4 = st.columns(4)
col1.metric("Rows", f"{len(data):,}")
col2.metric("People", f"{data['userid'].nunique():,}")
col3.metric("Got an offer", f"{data[TARGET].mean() * 100:.1f}%")
col4.metric("Years", f"{data['year'].min()}-{data['year'].max()}")

# Show how the share of people with an offer changed over the years
st.subheader("Share of people who got an offer, by year (%)")
st.bar_chart(data.groupby("year")[TARGET].mean() * 100)

# Compare people who are searching for a job with people who are not
st.subheader("Share of people who got an offer, by job search (%)")
by_search = data.groupby("searching")[TARGET].mean() * 100
by_search.index = ["Not searching", "Searching"]
st.bar_chart(by_search)
st.write(
    f"People who were searching for a job got an offer {by_search['Searching']:.1f}% of the time, "
    f"against {by_search['Not searching']:.1f}% for people who were not searching."
)

st.write("Use the menu on the left to explore the data, see the preprocessing, train models and make a prediction.")

st.caption(
    "Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank of New York (FRBNY). "
    "The SCE data are available without charge at http://www.newyorkfed.org/microeconomics/sce and may be "
    "used subject to license terms posted there. FRBNY disclaims any responsibility for this analysis "
    "and interpretation of Survey of Consumer Expectations data."
)
