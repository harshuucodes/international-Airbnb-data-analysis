# 🏠 Airbnb Analytics Web App

An interactive, beginner-friendly analytics dashboard built with **Python**, **Streamlit**, **Pandas**, and **Plotly** to explore Airbnb listings across 10 major global cities.

---

## 📖 Project Overview

This project provides an easy-to-use web interface to analyze Airbnb listings. Users can select a global city to view essential key performance indicators (KPIs) like total listings, median prices, and average ratings, alongside interactive charts comparing prices and satisfaction scores by room type.

The dataset covers over 279,000 listings across Paris, New York, Sydney, Rome, Rio de Janeiro, Istanbul, Mexico City, Bangkok, Cape Town, and Hong Kong.

---

## 🛠️ Technologies Used

* **[Python](https://www.python.org/)**: Core programming language.
* **[Streamlit](https://streamlit.io/)**: Rapid web application framework for data science.
* **[Pandas](https://pandas.pydata.org/)**: Data loading, filtering, grouping, and statistical aggregation.
* **[NumPy](https://numpy.org/)**: Numerical operations and data validation.
* **[Plotly Express](https://plotly.com/python/)**: Interactive, responsive data visualizations.

---

## ✨ Main Website Features

* **City Selector**: Interactive sidebar dropdown to switch between 10 global cities.
* **Key Performance Indicators (KPI Cards)**:
  * **Total Listings**: Total number of properties recorded in the selected city.
  * **Median Nightly Price**: Typical price per night (calculated from active stays `price > 0`, in local currency).
  * **Average Guest Rating**: Overall satisfaction score out of 100 (unreviewed listings are excluded to prevent skewed averages).
* **Interactive Visualizations**:
  * **Average Price by Room Type**: Bar chart showing nightly cost differences across *Entire place*, *Private room*, *Hotel room*, and *Shared room*.
  * **Average Guest Rating by Room Type**: Bar chart evaluating guest ratings across room categories.
* **High-Performance Caching**: Powered by `@st.cache_data` to ensure near-instantaneous response times when switching cities.

---

## 🚀 Getting Started Locally

### Prerequisites

Ensure you have **Python 3.10+** installed on your system.

### 1. Clone or Open the Project

Open your terminal or command prompt and navigate to the project directory:

```bash
cd "path/to/Airbnb+Data"
```

### 2. Set Up a Virtual Environment (Recommended)

Create and activate a virtual environment to isolate project dependencies:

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

Install all required packages using `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Run the Application

Start the Streamlit development server:

```bash
streamlit run app.py
```

The web app will automatically launch in your default web browser at `http://localhost:8501`.

---

## 📁 Project Structure

```text
├── app.py                # Main Streamlit web application
├── data_analysis.py      # Exploratory data analysis script
├── requirements.txt      # Python package dependencies
├── README.md             # Project documentation
├── .gitignore            # Git exclusion rules
└── data/
    └── Listings.csv      # Raw Airbnb listings dataset
```

---

## ⚠️ Data Notes & Currency Disclaimer

* **Currencies**: Prices are recorded in each country's **local currency** (e.g., Paris in EUR, New York in USD, Bangkok in THB, Cape Town in ZAR). Prices should never be directly compared across different cities without conversion.
* **Missing Ratings**: New or inactive listings with no reviews have missing rating scores; these are excluded from ratings calculations rather than treated as zero.
