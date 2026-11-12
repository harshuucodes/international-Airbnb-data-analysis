"""
Airbnb Analytics - Data Preparation Script
===========================================
This script creates a lightweight, clean version of the Airbnb dataset
specifically tailored for the Streamlit web application.

It extracts only the 5 essential columns required for the dashboard:
- listing_id
- city
- room_type
- price
- review_scores_rating

Original data is preserved completely. The reduced dataset is saved as
'data/listings_clean.csv'.

Author: Airbnb Analytics Project
"""

import os
import pandas as pd


def get_paths():
    """
    Resolves paths for the original dataset and the target cleaned dataset.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Locate original Listings.csv
    candidates = [
        os.path.join(base_dir, "data", "Listings.csv"),
        os.path.join(base_dir, "Airbnb Data", "Listings.csv"),
        os.path.join("data", "Listings.csv"),
        os.path.join("Airbnb Data", "Listings.csv"),
        "Listings.csv"
    ]
    
    source_path = None
    for path in candidates:
        if os.path.exists(path):
            source_path = path
            break

    if source_path is None:
        raise FileNotFoundError("Could not locate original Listings.csv in data/ or Airbnb Data/.")

    # Determine destination folder (prefer 'data', fallback to base_dir)
    dest_dir = os.path.join(base_dir, "data")
    if not os.path.exists(dest_dir):
        dest_dir = base_dir

    dest_path = os.path.join(dest_dir, "listings_clean.csv")
    return source_path, dest_path


def format_size(size_bytes):
    """
    Formats byte count into a human-readable string (MB and bytes).
    """
    size_mb = size_bytes / (1024 * 1024)
    return f"{size_mb:.2f} MB ({size_bytes:,} bytes)"


def main():
    print("=" * 70)
    print("AIRBNB DATASET PREPARATION")
    print("=" * 70)

    # 1. Resolve paths
    source_path, dest_path = get_paths()
    print(f"Source file : {source_path}")
    print(f"Target file : {dest_path}\n")

    # Required columns for the Streamlit web application
    required_cols = [
        "listing_id",
        "city",
        "room_type",
        "price",
        "review_scores_rating"
    ]

    # 2. Read the original dataset using latin-1 encoding
    print("Reading original Listings.csv (this may take a few seconds)...")
    # Using usecols loads only the necessary columns directly into memory
    df_clean = pd.read_csv(
        source_path,
        encoding="latin-1",
        usecols=required_cols,
        low_memory=False
    )
    print("Original file read successfully!\n")

    # 3. Check that all required columns are present
    missing_cols = [col for col in required_cols if col not in df_clean.columns]
    if missing_cols:
        raise ValueError(f"Error: Missing required columns: {missing_cols}")
    print("Verification: All 5 required columns are present.")
    print(f"Columns: {list(df_clean.columns)}\n")

    # 4. Display missing values in each retained column
    print("-" * 70)
    print("Missing Values in Retained Columns:")
    print("-" * 70)
    missing_counts = df_clean.isnull().sum()
    missing_pcts = (missing_counts / len(df_clean)) * 100
    missing_summary = pd.DataFrame({
        "Missing Count": missing_counts,
        "Percentage (%)": missing_pcts.round(2)
    })
    print(missing_summary.to_string())
    print("\nNote: Missing ratings are preserved as NaN (not replaced with zero).\n")

    # 5. Save the reduced dataset as listings_clean.csv
    # index=False avoids writing an extra unnecessary row index column
    print(f"Saving reduced dataset to: {dest_path} ...")
    df_clean.to_csv(dest_path, index=False, encoding="utf-8")
    print("File saved successfully!\n")

    # 6. Verify that the saved dataset can be loaded again successfully
    print("Verifying that the reduced dataset loads back cleanly...")
    df_verify = pd.read_csv(dest_path, encoding="utf-8")
    assert df_verify.shape == df_clean.shape, "Row/column count mismatch after reload!"
    assert list(df_verify.columns) == required_cols, "Column mismatch after reload!"
    print("Verification successful: File reloaded cleanly with identical dimensions.\n")

    # 7. Compare file sizes and display reduction statistics
    orig_size = os.path.getsize(source_path)
    clean_size = os.path.getsize(dest_path)
    pct_reduction = ((orig_size - clean_size) / orig_size) * 100

    print("=" * 70)
    print("DATASET SIZE COMPARISON & SUMMARY")
    print("=" * 70)
    print(f"Original Dataset Size : {format_size(orig_size)}")
    print(f"Reduced Dataset Size  : {format_size(clean_size)}")
    print(f"File Size Reduction   : {pct_reduction:.2f}% smaller")
    print(f"Total Rows            : {len(df_verify):,}")
    print(f"Total Columns         : {df_verify.shape[1]} (from 33 original)")
    print("=" * 70)
    print("PREPARATION COMPLETE!")
    print("=" * 70)


if __name__ == "__main__":
    main()
