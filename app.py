import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Bangalore Restaurant Analysis",
    page_icon="🍽️",
    layout="wide"
)

# Load dataset
data_path = Path(__file__).parent / "data" / "restaurants.csv"
df = pd.read_csv(data_path)

# Title
st.title("🍽️ Bangalore Restaurant Market Analysis")
st.write("Explore restaurant ratings, cuisines and average costs.")

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Restaurants", len(df))
col2.metric("Average Rating", round(df["Rating"].mean(), 2))
col3.metric("Average Cost", f"₹{round(df['Average_Cost'].mean())}")

st.divider()

# Dataset
st.subheader("Restaurant Dataset")
st.dataframe(df, use_container_width=True)

# Cuisine analysis
st.subheader("Restaurants by Cuisine")
cuisine_count = df["Cuisine"].value_counts()
st.bar_chart(cuisine_count)

# Ratings
st.subheader("Restaurant Ratings")
rating_data = df.set_index("Restaurant")["Rating"]
st.bar_chart(rating_data)

# Average cost
st.subheader("Restaurant Average Cost")
cost_data = df.set_index("Restaurant")["Average_Cost"]
st.bar_chart(cost_data)

st.info("Note: This project uses sample practice data, not verified live market data.")