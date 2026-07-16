import streamlit as st

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Netflix Content Distribution & Trends",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------
# Title
# ----------------------------
st.title("🎬 Netflix Content Distribution and Trends")
st.subheader("A Comprehensive Data Science Project")

st.markdown("---")

# ----------------------------
# Project Overview
# ----------------------------
st.header("📖 Project Overview")

st.write("""
This data science project conducts a comprehensive analysis of **Netflix's content library**
from **2008 to 2021**, examining trends across content types, countries, genres,
ratings, directors, and release years.

The objective is to identify viewing and production patterns, understand global
content distribution, and generate actionable insights through interactive data
visualization and exploratory data analysis (EDA).
""")

# ----------------------------
# Research Questions
# ----------------------------
st.header("❓ Research Questions")

questions = [
    "How has Netflix's content library evolved between 2008 and 2021?",
    "What is the distribution of Movies and TV Shows on Netflix?",
    "Which countries contribute the largest number of Netflix titles?",
    "Which genres dominate Netflix's content catalog?",
    "How do content ratings vary across different types of content?",
    "Which directors and actors have the highest number of titles?",
    "What trends can be observed in movie durations and TV show seasons?",
    "How can interactive visualizations reveal hidden patterns and support business intelligence?"
]

for i, q in enumerate(questions, start=1):
    st.markdown(f"**{i}. {q}**")

st.markdown("---")

# ----------------------------
# Dataset Overview
# ----------------------------
st.header("📂 Dataset Overview")

st.subheader("Source")
st.info("Netflix Movies and TV Shows Dataset (Kaggle)")

st.subheader("Coverage")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
- 📅 **Period:** 2008–2021
- 🌍 **Geographic Coverage:** Multiple countries worldwide
- 🎬 **Content Types:** Movies and TV Shows
    """)

with col2:
    st.markdown("""
- 🎭 **Categories:** Genres, Ratings, Directors, Cast, Countries
- 📊 **Metrics:** Release Year, Date Added, Duration, Country, Genre, Content Rating
    """)

st.markdown("---")

# ----------------------------
# Important Considerations
# ----------------------------
st.header("⚠ Important Considerations")

tab1, tab2, tab3 = st.tabs(["📊 Data Quality", "📌 Data Limitations", "⚖ Ethical Framework"])

with tab1:
    st.write("""
The dataset contains missing values in attributes such as:

- Director
- Cast
- Country
- Date Added

These values are cleaned and preprocessed before analysis to ensure
reliable and accurate results.
""")

with tab2:
    st.write("""
The dataset represents Netflix content available during the specified period.

Limitations include:

- It may not include every title released globally.
- Some metadata fields are incomplete or unavailable.
- Results should be interpreted within these limitations.
""")

with tab3:
    st.write("""
This project is intended for **educational and analytical purposes only**.

The analysis is based solely on publicly available Netflix metadata and
demonstrates:

- Data Science
- Exploratory Data Analysis (EDA)
- Business Intelligence
- Data Visualization

No copyrighted streaming content is used.
""")

st.markdown("---")

# ----------------------------
# Project Objectives
# ----------------------------
st.header("🎯 Project Objectives")

objectives = [
    "Analyze Netflix content trends from 2008–2021.",
    "Compare Movies and TV Shows distribution.",
    "Identify leading content-producing countries.",
    "Explore genre popularity.",
    "Study ratings across content types.",
    "Identify top directors and actors.",
    "Analyze movie durations and TV show seasons.",
    "Develop interactive dashboards for business intelligence."
]

for obj in objectives:
    st.success(obj)

st.markdown("---")

# ----------------------------
# Footer
# ----------------------------
st.caption(
    "Developed using Streamlit | Netflix Content Distribution & Trends Dashboard"
)
