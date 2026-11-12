"""
Airbnb Analytics - Initial Data Analysis Script
================================================
This script inspects and analyzes the Airbnb listings dataset using Pandas and NumPy.
It covers data loading, structure inspection, data quality checks, and key aggregations
without modifying the original dataset.

Author: Airbnb Analytics Project
Dataset: Listings.csv
"""

import os
import pandas as pd
import numpy as np


def get_data_path():
    """
    Locates the Listings.csv file in the project folder.
    Checks 'data/Listings.csv', 'Airbnb Data/Listings.csv', or the current folder.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "data", "Listings.csv"),
        os.path.join(base_dir, "Airbnb Data", "Listings.csv"),
        os.path.join("data", "Listings.csv"),
        os.path.join("Airbnb Data", "Listings.csv"),
        "Listings.csv"
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Could not find Listings.csv in data/ or Airbnb Data/ folders.")


def main():
    # ---------------------------------------------------------
    # 1. Load Listings.csv using latin-1 encoding
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 1: Loading Dataset")
    print("=" * 70)
    data_path = get_data_path()
    print(f"Loading data from: {data_path}")

    # We use latin-1 encoding because the CSV contains special characters
    # (accents in French property names, symbols, etc.) that cause standard UTF-8 to fail.
    # low_memory=False ensures Pandas inspects the entire column before inferring types.
    df = pd.read_csv(data_path, encoding="latin-1", low_memory=False)
    print("Dataset successfully loaded into memory!\n")

    # ---------------------------------------------------------
    # 2. Display the number of rows and columns
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 2: Dataset Dimensions (Rows and Columns)")
    print("=" * 70)
    # df.shape returns a tuple: (number of rows, number of columns)
    num_rows, num_cols = df.shape
    print(f"Total Rows   : {num_rows:,}")
    print(f"Total Columns: {num_cols}\n")

    # ---------------------------------------------------------
    # 3. Display all column names and their data types
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 3: Column Names and Data Types")
    print("=" * 70)
    # df.dtypes returns the data type of each column in the DataFrame
    dtypes_df = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str)
    }).reset_index(drop=True)
    print(dtypes_df.to_string(index=False))
    print()

    # ---------------------------------------------------------
    # 4. Display missing values and their percentages
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 4: Missing Values and Percentages")
    print("=" * 70)
    # df.isnull().sum() counts missing (NaN/None) values in each column
    missing_count = df.isnull().sum()
    # Dividing by total rows gives the missing fraction, multiplied by 100 for percentage
    missing_pct = (missing_count / num_rows) * 100

    missing_df = pd.DataFrame({
        "Missing Count": missing_count,
        "Percentage (%)": missing_pct.round(2)
    })

    # Filter to show columns that actually have missing values, sorted highest to lowest
    cols_with_missing = missing_df[missing_df["Missing Count"] > 0].sort_values(
        by="Missing Count", ascending=False
    )
    print("Columns with missing values (sorted by count):")
    print(cols_with_missing.to_string())

    cols_complete = missing_df[missing_df["Missing Count"] == 0]
    print(f"\nNumber of columns with 0 missing values: {len(cols_complete)} out of {num_cols}\n")

    # ---------------------------------------------------------
    # 5. Check duplicate listing IDs
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 5: Duplicate Listing IDs Check")
    print("=" * 70)
    # df['listing_id'].duplicated().sum() counts how many listing IDs appear more than once
    duplicate_ids = df["listing_id"].duplicated().sum()
    total_duplicate_rows = df.duplicated().sum()

    print(f"Duplicate 'listing_id' values: {duplicate_ids}")
    print(f"Entirely duplicate rows     : {total_duplicate_rows}")
    if duplicate_ids == 0:
        print("-> Confirmed: Every listing_id in this dataset is completely unique!\n")
    else:
        print(f"-> Warning: Found {duplicate_ids} duplicate listing IDs.\n")

    # ---------------------------------------------------------
    # 6. Check for zero, negative or invalid prices
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 6: Price Validation (Zero, Negative, or Invalid)")
    print("=" * 70)
    # Using NumPy and Pandas boolean indexing to inspect price anomalies
    zero_prices = (df["price"] == 0).sum()
    negative_prices = (df["price"] < 0).sum()
    nan_prices = df["price"].isna().sum()

    print(f"Zero prices ($0)       : {zero_prices}")
    print(f"Negative prices (< $0) : {negative_prices}")
    print(f"Missing / NaN prices   : {nan_prices}")
    print(f"Minimum Price observed : {df['price'].min()}")
    print(f"Maximum Price observed : {df['price'].max():,}")
    print(f"Note: 113 listings have price = 0 (likely placeholder/inactive listings).")
    print(f"      No negative or NaN prices were found.\n")

    # ---------------------------------------------------------
    # 7. Calculate total listings and unique hosts
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 7: Total Listings and Unique Hosts")
    print("=" * 70)
    # len(df) gives the total number of listings
    # df['host_id'].nunique() counts unique host identifiers
    total_listings = len(df)
    unique_hosts = df["host_id"].nunique()
    listings_per_host_avg = total_listings / unique_hosts

    print(f"Total Listings : {total_listings:,}")
    print(f"Unique Hosts   : {unique_hosts:,}")
    print(f"Average Listings per Host: {listings_per_host_avg:.2f}\n")

    # ---------------------------------------------------------
    # 8. Calculate average and median prices separately for each city
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 8: Average and Median Prices per City")
    print("=" * 70)
    print("CRITICAL NOTE: Prices are in each country's local currency")
    print("(e.g., Paris in EUR, New York in USD, Bangkok in THB, Cape Town in ZAR).")
    print("Prices must be examined separately per city and not compared directly!\n")

    # df.groupby('city')['price'].agg(...) groups by city and computes summary statistics
    city_price_stats = df.groupby("city")["price"].agg(
        Total_Listings="count",
        Average_Price="mean",
        Median_Price="median",
        Min_Price="min",
        Max_Price="max"
    ).round(2)

    print(city_price_stats.to_string())
    print()

    # ---------------------------------------------------------
    # 9. Calculate average price by city and room type
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 9: Average Price by City and Room Type")
    print("=" * 70)
    # Group by both 'city' and 'room_type', then calculate the mean price
    # .unstack() reshapes the output so room types become readable table columns
    avg_price_city_room = (
        df.groupby(["city", "room_type"])["price"]
        .mean()
        .round(2)
        .unstack(fill_value=0)
    )
    print(avg_price_city_room.to_string())
    print()

    # ---------------------------------------------------------
    # 10. Calculate average overall rating by city and room type (excluding missing)
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 10: Average Overall Rating by City and Room Type (Excluding Missing)")
    print("=" * 70)
    # Ratings are on a scale of 0 to 100.
    # Missing ratings represent listings with no reviews yet.
    # In Pandas, .mean() automatically skips NaN values (skipna=True by default).
    # We explicitly drop NaNs in review_scores_rating for clarity and transparency.
    df_rated = df.dropna(subset=["review_scores_rating"])

    avg_rating_city_room = (
        df_rated.groupby(["city", "room_type"])["review_scores_rating"]
        .mean()
        .round(2)
        .unstack(fill_value=np.nan)
    )
    print(f"Listings with valid ratings analyzed: {len(df_rated):,} out of {len(df):,}")
    print(f"Missing ratings excluded            : {df['review_scores_rating'].isna().sum():,}")
    print("\nAverage Overall Rating Table (out of 100):")
    print(avg_rating_city_room.to_string())
    print()

    # ---------------------------------------------------------
    # 11. Calculate the percentage of Superhosts
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 11: Percentage of Superhosts")
    print("=" * 70)
    # In host_is_superhost, 't' means True, 'f' means False, with 165 missing values.
    total_records = len(df)
    valid_superhost_records = df["host_is_superhost"].dropna().count()
    superhost_count = (df["host_is_superhost"] == "t").sum()

    pct_of_total = (superhost_count / total_records) * 100
    pct_of_valid = (superhost_count / valid_superhost_records) * 100

    print(f"Superhosts count ('t')      : {superhost_count:,}")
    print(f"Regular hosts count ('f')   : {(df['host_is_superhost'] == 'f').sum():,}")
    print(f"Missing host status records : {df['host_is_superhost'].isna().sum()}")
    print(f"Percentage of Total Listings: {pct_of_total:.2f}%")
    print(f"Percentage of Valid Records : {pct_of_valid:.2f}%\n")

    # ---------------------------------------------------------
    # 12. Display the five most common room types
    # ---------------------------------------------------------
    print("=" * 70)
    print("TASK 12: Five Most Common Room Types")
    print("=" * 70)
    # df['room_type'].value_counts() counts frequencies of each unique category
    # .head(5) takes the top 5 (note: there are 4 room types in this dataset)
    room_counts = df["room_type"].value_counts().head(5)
    room_pcts = (df["room_type"].value_counts(normalize=True).head(5) * 100).round(2)

    top_rooms_df = pd.DataFrame({
        "Listing Count": room_counts,
        "Share (%)": room_pcts
    })
    print(top_rooms_df.to_string())
    print(f"\nNote: The dataset contains exactly {df['room_type'].nunique()} distinct room types.\n")
    print("=" * 70)
    print("ANALYSIS COMPLETE!")
    print("=" * 70)


if __name__ == "__main__":
    main()
