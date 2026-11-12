# 🏠 Global Airbnb Analytics & Performance Dashboard

A comprehensive, multi-platform short-term rental analytics portfolio featuring an **interactive Power BI Business Intelligence Dashboard** and a **responsive Python & Streamlit Web Application** analyzing Airbnb listings across 10 major global cities.

---

## 📖 Project Overview

This repository provides an end-to-end exploration of international Airbnb performance. The analysis is presented through two complementary platforms:

1. **Power BI Performance Dashboard**: An enterprise-grade business intelligence report focusing on market seasonality, revenue/pricing patterns, host verification and credibility, customer feedback, and multi-city international benchmarks.
2. **Python & Streamlit Web App**: A lightweight, interactive web application enabling users to filter by city, inspect real-time Key Performance Indicators (KPIs), and explore room-type pricing and guest rating distributions with dynamic Plotly charts.

The dataset covers over 279,000 listings across **Paris, New York, Sydney, Rome, Rio de Janeiro, Istanbul, Mexico City, Bangkok, Cape Town, and Hong Kong**.

---

## 🛠️ Technologies Used

### Business Intelligence & Reporting
* **Microsoft Power BI Desktop**: Report design, data visualization, and analytical storytelling.
* **Power Query**: Data ingestion, cleaning, transformation, and type profiling.
* **DAX (Data Analysis Expressions)**: Custom calculated measures, ratios, and dynamic KPI development.
* **Data Modelling**: Star/snowflake-ready analytical schemas and relationship management.

### Web Application & Data Science
* **Python**: Core scripting language for data processing and web serving.
* **Streamlit**: Rapid web application framework powering the interactive browser dashboard.
* **Pandas**: High-performance data manipulation, filtering, and statistical aggregations.
* **NumPy**: Numerical operations, condition masking, and data validation.
* **Plotly Express**: Modern, interactive charts with custom tooltips and styling.

### Version Control & Collaboration
* **Git & GitHub**: Version control, release management, and issue tracking.
* **GitHub Desktop**: Repository management and local sync workflows.

---

## 📊 Part 1: Power BI Performance Dashboard

### Key Analytical Pillars
* **Seasonality**: Uncovers monthly and quarterly booking trends and shifts in market demand over time.
* **Pricing Analysis**: Evaluates nightly price distributions, variances, and rate benchmarks across international markets.
* **Host Credibility & Trust**: Analyzes how host verification, profile completeness, response time, and Superhost status correlate with listing success.
* **Customer Reviews & Ratings**: Breaks down guest ratings across accuracy, cleanliness, check-in, communication, location, and overall value.
* **International Benchmarking**: Delivers head-to-head comparisons of listing volume and guest satisfaction across 10 global destinations.

### Analytical Workflow
1. **Data Preparation**: Cleaned and transformed raw listing files using Power Query.
2. **Data Modelling**: Constructed an organized dimensional data model with established table relationships.
3. **Measure Formulation**: Developed specialized DAX measures for seasonal indexes, average prices, and satisfaction KPIs.
4. **Visual Design**: Built an intuitive multi-page layout with structured cards, slicers, and interactive visuals.

### How to Access the Power BI Dashboard
* **Option 1 — View PDF Report (No Power BI Required):** Open [International_Airbnb_Performance_Dashboard.pdf](International_Airbnb_Performance_Dashboard.pdf) to inspect the exported report pages.
* **Option 2 — Open Power BI Template (`.pbit`):**
  1. Open [airbnb project.pbit](airbnb%20project.pbit) with **Microsoft Power BI Desktop**.
  2. Point the data source to your local Airbnb dataset folder when prompted to refresh and explore the interactive visuals.

### Skills Demonstrated
* Exploratory Data Analysis (EDA)
* Business Intelligence (BI) Dashboard Architecture
* Star Schema & Relational Data Modelling
* Advanced DAX Formula Construction
* Trend, Seasonality, and Cohort Analysis

---

## 🌐 Part 2: Python & Streamlit Web Application

### Main Features
* **Interactive City Filter**: Sidebar selector allowing seamless toggling across all 10 cities.
* **Real-Time KPI Metric Cards**:
  * **Total Listings**: Property count within the selected market.
  * **Median Nightly Price**: Calculated for active stays (`price > 0`) in the destination's native currency.
  * **Average Guest Rating**: Overall satisfaction score out of 100 (unreviewed properties are excluded to preserve statistical validity).
* **Dynamic Plotly Visualizations**:
  * **Average Price by Room Type**: Compares rates across *Entire place*, *Private room*, *Hotel room*, and *Shared room*.
  * **Average Guest Rating by Room Type**: Highlights guest satisfaction across different room categories.
* **Optimized Performance**: Uses `@st.cache_data` to cache the cleaned dataset in memory, ensuring instant updates when changing filters.

---

## 🚀 Running the Streamlit App Locally

### Prerequisites
* **Python 3.10+** installed on your system.

### 1. Clone or Open the Repository
```bash
cd "path/to/Airbnb+Data"
```

### 2. Set Up a Virtual Environment (Recommended)
* **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch the Web Application
```bash
streamlit run app.py
```
The application will start automatically in your browser at `http://localhost:8501`.

---

## 📁 Repository Structure

```text
├── airbnb project.pbit                             # Power BI template report
├── International_Airbnb_Performance_Dashboard.pdf  # Exported Power BI dashboard report (PDF)
├── Tools used                                      # Power BI tools & techniques reference
├── app.py                                          # Streamlit web application
├── data_analysis.py                                # Exploratory data analysis script
├── prepare_data.py                                 # Data cleaning and reduction script
├── requirements.txt                                # Python package dependencies
├── README.md                                       # Unified project documentation
├── .gitignore                                      # Git exclusion rules
├── Data Sources Used/                              # Reference data dictionaries
│   ├── Listings_data_dictionary.csv
│   └── Reviews_data_dictionary.csv
└── data/
    └── listings_clean.csv                          # Optimized dataset for the Streamlit web app
```

---

## ⚠️ Data Notes & Currency Disclaimer

* **Native Currencies**: Listing prices are recorded in the host destination's **local currency** (e.g., Paris in EUR, New York in USD, Bangkok in THB, Cape Town in ZAR). To ensure analytical accuracy, prices are evaluated within individual markets rather than compared directly across currencies.
* **Missing Ratings**: New or inactive listings without guest reviews have missing ratings. These are omitted from rating averages rather than populated with zeros, preventing artificial downward bias.

---

**Built with Microsoft Power BI | DAX | Python | Streamlit | Pandas | Plotly**
