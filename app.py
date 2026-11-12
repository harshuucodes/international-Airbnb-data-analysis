"""
Airbnb Analytics Web App
========================
A beginner-friendly Streamlit web application to explore Airbnb listings,
nightly prices, and guest ratings across global cities.

Author: Airbnb Analytics Project
Dataset: listings_clean.csv (reduced dataset for deployment)
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. Page Configuration & Title
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Airbnb Analytics",
    page_icon="🏠",
    layout="wide"
)

st.title("Airbnb Analytics")
st.write(
    "Explore overview statistics, nightly prices, and guest ratings across "
    "different room types for major global cities."
)

# -----------------------------------------------------------------------------
# 2. Data Loading with Streamlit Caching
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    """
    Loads data/listings_clean.csv into memory.
    Streamlit caching (@st.cache_data) ensures the file is loaded only once,
    keeping the website fast and responsive on user interactions.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "data", "listings_clean.csv"),
        os.path.join(base_dir, "listings_clean.csv"),
        os.path.join("data", "listings_clean.csv"),
        "listings_clean.csv",
        # Fallback to original Listings.csv if clean file is not found
        os.path.join(base_dir, "data", "Listings.csv"),
        os.path.join(base_dir, "Airbnb Data", "Listings.csv"),
        os.path.join("data", "Listings.csv"),
        "Listings.csv"
    ]
    
    file_path = None
    for path in candidates:
        if os.path.exists(path):
            file_path = path
            break
            
    if file_path is None:
        st.error("Could not find 'listings_clean.csv' or 'Listings.csv' in the project directory.")
        st.stop()

    # Load the cleaned dataset
    try:
        df = pd.read_csv(file_path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding="latin-1", low_memory=False)
        
    return df


# Load data into our session
df = load_data()

# -----------------------------------------------------------------------------
# 3. Sidebar Filters
# -----------------------------------------------------------------------------
st.sidebar.header("Filter Options")

# Get list of unique cities sorted alphabetically
available_cities = sorted(df["city"].dropna().unique())

# City selection dropdown
selected_city = st.sidebar.selectbox(
    "Select a City",
    options=available_cities,
    index=0
)

# Filter the dataset for the selected city
# We never compare prices across different cities because each city uses local currency.
city_df = df[df["city"] == selected_city]

# -----------------------------------------------------------------------------
# 4. KPI Metrics Section
# -----------------------------------------------------------------------------
st.subheader(f"Overview for {selected_city}")

# 1. Total listings in the selected city
total_listings = len(city_df)

# 2. Median nightly price (excluding zero or invalid prices <= 0)
valid_prices = city_df[city_df["price"] > 0]["price"]
median_price = valid_prices.median() if not valid_prices.empty else 0.0

# 3. Average guest rating (excluding missing/NaN ratings without treating them as zero)
valid_ratings = city_df["review_scores_rating"].dropna()
avg_rating = valid_ratings.mean() if not valid_ratings.empty else 0.0

# Display 3 KPI cards side-by-side using Streamlit columns
kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        label="Total Listings",
        value=f"{total_listings:,}"
    )

with kpi2:
    st.metric(
        label="Median Nightly Price",
        value=f"{median_price:,.0f}",
        help="Calculated for active listings (price > 0). Expressed in local currency."
    )

with kpi3:
    st.metric(
        label="Average Guest Rating",
        value=f"{avg_rating:.1f} / 100",
        help="Calculated exclusively from listings with guest reviews (unreviewed excluded)."
    )

st.divider()

# -----------------------------------------------------------------------------
# 5. Visualizations Section (Plotly Charts)
# -----------------------------------------------------------------------------
st.subheader("Room Type Comparisons")

chart_col1, chart_col2 = st.columns(2)

# --- Chart 1: Average Price by Room Type ---
with chart_col1:
    # Filter for positive prices to exclude $0 placeholders
    price_by_room = (
        city_df[city_df["price"] > 0]
        .groupby("room_type")["price"]
        .mean()
        .round(2)
        .reset_index(name="avg_price")
        .sort_values(by="avg_price", ascending=False)
    )

    fig_price = px.bar(
        price_by_room,
        x="room_type",
        y="avg_price",
        text_auto=".2f",
        title=f"Average Nightly Price by Room Type ({selected_city})",
        labels={
            "room_type": "Room Type",
            "avg_price": "Average Nightly Price (Local Currency)"
        },
        color="room_type"
    )
    fig_price.update_layout(
        showlegend=False,
        xaxis_title="Room Type",
        yaxis_title="Average Price",
        margin=dict(l=20, r=20, t=50, b=20)
    )
    st.plotly_chart(fig_price)

# --- Chart 2: Average Rating by Room Type ---
with chart_col2:
    # Exclude missing ratings (NaNs) so unreviewed properties do not skew results
    rating_by_room = (
        city_df.dropna(subset=["review_scores_rating"])
        .groupby("room_type")["review_scores_rating"]
        .mean()
        .round(2)
        .reset_index(name="avg_rating")
        .sort_values(by="avg_rating", ascending=False)
    )

    fig_rating = px.bar(
        rating_by_room,
        x="room_type",
        y="avg_rating",
        text_auto=".2f",
        title=f"Average Guest Rating by Room Type ({selected_city})",
        labels={
            "room_type": "Room Type",
            "avg_rating": "Average Rating (out of 100)"
        },
        color="room_type"
    )
    fig_rating.update_layout(
        showlegend=False,
        xaxis_title="Room Type",
        yaxis_title="Average Rating (0–100)",
        yaxis_range=[80, 100],  # Zoom into ratings range for clearer visual contrast
        margin=dict(l=20, r=20, t=50, b=20)
    )
    st.plotly_chart(fig_rating)
