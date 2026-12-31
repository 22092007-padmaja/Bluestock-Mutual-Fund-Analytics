
# Bluestock Mutual Fund Analytics

## 1. Project Overview

Bluestock Mutual Fund Analytics is a data analytics project focused on analysing mutual fund industry data, fund performance, investor transactions, and SIP trends.

The project uses Python for data processing and analysis, SQLite for data storage, SQL for querying, and Power BI for interactive visualisation.

## 2. Project Objectives

- Collect and organise mutual fund datasets.
- Clean and preprocess raw data.
- Store structured data in an SQLite database.
- Analyse fund returns and risk metrics.
- Explore investor transactions and SIP trends.
- Build interactive Power BI dashboards.
- Develop a mutual fund recommendation system based on risk appetite.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas, NumPy | Data cleaning and manipulation |
| Matplotlib, Seaborn, Plotly | Data visualisation |
| SciPy | Statistical calculations |
| SQLite | Database management |
| SQL | Data querying |
| Power BI | Interactive dashboards |
| Jupyter Notebook | Exploratory analysis |

## 4. Project Structure

```text
Bluestock_Mutual_Fund_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── data_ingestion.py
│   └── data_cleaning.py
│
├── scripts/
│   ├── fund_master_exploration.py
│   ├── inspect_analytics_data.py
│   ├── live_nav_fetch.py
│   ├── recommender.py
│   └── verify_database.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── reports/
│
├── dashboards/
│
├── create_database.py
├── load_database.py
├── run_pipeline.py
├── requirements.txt
└── README.md
```

## 5. Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## 6. Running the Project

Run the complete data pipeline from the project root:

```bash
python run_pipeline.py
```

The pipeline executes:

1. Data cleaning
2. Database creation
3. Loading processed datasets into SQLite
4. Database verification

## 7. Database

The project uses SQLite (`bluestock_mf.db`) to store structured mutual fund data.

The database contains dimension and fact tables covering:

- Fund information
- NAV history
- Investor transactions
- Fund performance
- Assets under management (AUM)
- Portfolio holdings
- Benchmark data
- SIP-related information

## 8. SQL Queries

The `sql/queries.sql` file contains SQL queries used to explore and analyse the mutual fund database.

These queries can be used for:

- Fund performance analysis
- NAV data analysis
- Fund house comparisons
- Investor transaction analysis
- SIP trend analysis
- AUM analysis

## 9. Power BI Dashboard

The Power BI dashboard contains four main pages:

1. Industry Overview
2. Fund Performance
3. Investor Analytics
4. SIP & Market Trends

The dashboards provide interactive visualisations, KPI cards, charts, filters, and fund performance comparisons.

## 10. Analytics

The project includes:

- Mutual fund return analysis
- CAGR calculations
- Sharpe and Sortino ratios
- Alpha and beta analysis
- Maximum drawdown
- Risk-based fund recommendations
- Investor transaction analysis
- SIP and market trend analysis

## 11. Limitations

- The analysis is based on the datasets available in this project.
- Some datasets cover limited periods.
- Five-year CAGR is unavailable for schemes without sufficient historical NAV data.
- Fund recommendations are analytical outputs and are not financial advice.

## 12. Conclusion

This project demonstrates an end-to-end data analytics workflow, including data ingestion, cleaning, database management, SQL querying, exploratory analysis, performance evaluation, and interactive dashboard development.
