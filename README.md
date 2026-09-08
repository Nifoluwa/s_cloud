# 📊 Transaction Analytics Dashboard

An interactive **Streamlit transaction analytics dashboard** for exploring transaction volumes, user activity, transaction performance, device usage, and fraudulent transactions.

The application transforms raw transaction data through an ETL pipeline and presents the cleaned data through an interactive multi-page dashboard with filters, KPI cards, charts, and transaction-level exploration.

## 🚀 Overview

This project demonstrates how Python, Pandas, Streamlit, and Plotly can be combined to build an interactive business analytics dashboard.

The dashboard allows users to:

* Monitor total transactions
* Analyze total transaction volume
* Track users served
* Examine average daily and monthly transactions
* Monitor fraudulent transactions
* Analyze successful vs. unsuccessful transactions
* Compare transaction types
* Analyze transaction trends over time
* Filter transactions by device
* Filter transactions by transaction type
* Filter transactions by date
* Search individual transactions
* Explore transactions for a specific date

The application is implemented as a multi-page Streamlit application.

---

## ✨ Features

### 📌 Executive KPI Dashboard

The main dashboard displays key business metrics:

| Metric                       | Description                                                |
| ---------------------------- | ---------------------------------------------------------- |
| Total Transactions           | Total number of transactions matching the selected filters |
| Total Transaction Volume     | Monetary value of filtered transactions                    |
| Total Users Served           | Number of users represented in the selected data           |
| Average Daily Transactions   | Average transaction count per day                          |
| Average Monthly Transactions | Average transaction count per month                        |
| Fraudulent Transactions (%)  | Percentage of transactions identified as fraudulent        |

The dashboard also calculates metric deltas against the previous dashboard state.

---

### 🔎 Interactive Filters

Users can filter the dashboard using:

* Transaction type
* Device used
* Start date
* End date

The available filter values are dynamically generated from the dataset.

---

### 📈 Transaction Visualizations

The visualization page provides several interactive Plotly charts:

#### Transaction Volume by Type

A bar chart showing transaction volumes grouped by transaction type.

#### Monthly Transaction Volume

A line chart showing how transaction volume changes over time.

#### Fraudulent Transactions

A pie chart comparing fraudulent and non-fraudulent transactions.

#### Successful Transactions

A pie chart showing the distribution of successful transaction outcomes.

These charts are implemented using Plotly Express.

---

### 🔍 Transaction-Level Exploration

The application provides two ways to inspect individual transaction records.

#### Transaction ID Search

Users can select a transaction ID and view the corresponding record.

#### Date Search

Users can select a transaction date and view all transactions recorded on that date.

---

## 🏗️ Application Architecture

```text
                    ┌───────────────────────┐
                    │ Raw Transaction Data  │
                    │ transaction_data.csv  │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │      ETL Pipeline     │
                    │                       │
                    │ • Remove duplicates   │
                    │ • Clean categories    │
                    │ • Parse timestamps    │
                    │ • Extract date/time   │
                    │ • Extract coordinates │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │  Clean Transaction    │
                    │       Dataset         │
                    └───────────┬───────────┘
                                │
                                ▼
              ┌─────────────────────────────────┐
              │        Streamlit Dashboard      │
              │                                 │
              │  ┌─────────────┐ ┌────────────┐ │
              │  │ Main Page   │ │ Visuals    │ │
              │  │             │ │ Page       │ │
              │  └─────────────┘ └────────────┘ │
              └─────────────────────────────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │ Interactive Analytics │
                    │                       │
                    │ KPIs • Charts • Data  │
                    │ Filters • Lookups     │
                    └───────────────────────┘
```

---

## 🛠️ Technology Stack

### Programming Language

* Python

### Data Processing

* Pandas

### Dashboard

* Streamlit

### Visualization

* Plotly Express

### Number Formatting

* Babel

The repository's `requirements.txt` currently specifies **Babel, pandas, plotly, and streamlit**.

---

## 📂 Project Structure

```text
Streamlit_Cloud/
│
├── .streamlit/
│   └── ...
│
├── datasets/
│   └── transaction_data.csv
│
├── __pycache__/
│
├── app_entry.py
├── etl.py
├── help.py
├── main_page.py
├── page_2.py
├── application_logs.log
├── requirements.txt
└── README.md
```

The repository currently contains the application entry point, two dashboard pages, helper functions, an ETL script, dataset files, logging, and dependency definitions.

---

## 🧩 Application Components

### `app_entry.py`

This is the Streamlit application entry point.

It:

* Configures the Streamlit page layout
* Configures rotating application logs
* Registers the dashboard pages
* Creates the sidebar
* Provides navigation between the main dashboard and visualization page

The application uses Streamlit's page/navigation APIs to register `main_page.py` and `page_2.py`.

---

### `main_page.py`

The main analytics dashboard.

It loads the transaction data, initializes application state, creates the filtering interface, calculates dashboard metrics, and renders KPI cards.

The dashboard currently presents:

```text
Total Transactions
Total Transaction Volume
Total Users Served

Average Daily Transactions
Average Monthly Transactions
Fraudulent Transactions (%)
```

It also calculates changes between the current and previous metric states.

---

### `page_2.py`

The visualization and transaction exploration page.

It provides:

```text
Transaction Volume by Type
            ↓
Monthly Transaction Volume
            ↓
Fraudulent vs Non-Fraudulent
            ↓
Successful vs Unsuccessful
            ↓
Transaction ID Lookup
            ↓
Transaction Date Lookup
```

Plotly Express is used for the charts, while Streamlit handles their rendering and the interactive data tables.

---

### `help.py`

Contains reusable helper functions used throughout the dashboard.

The main application imports functions including:

* `get_data`
* `init_state`
* `render_filters`
* `data_computations`
* `graph_computations`
* `integer_metric_card`
* `currency_metric_card`

This separates reusable dashboard logic from the page-specific presentation code.

---

### `etl.py`

The ETL script prepares the raw transaction dataset.

The pipeline:

1. Loads `datasets/transaction_data.csv`
2. Removes duplicate records
3. Corrects inconsistent device labels
4. Corrects inconsistent transaction-status labels
5. Converts timestamps to datetime
6. Creates transaction dates
7. Creates transaction times
8. Extracts transaction months
9. Cleans geolocation values
10. Extracts longitude and latitude
11. Saves the cleaned dataset

The transformed data is written to:

```text
datasets/Clean_data_two.csv
```

---

## 🔄 ETL Pipeline

The raw dataset contains inconsistencies that are handled before visualization.

### Device Standardization

Values such as:

```text
Deskto → Desktop
Mobil  → Mobile
```

are corrected.

### Transaction Status Standardization

Values such as:

```text
Faile  → Failed
Succes → Success
```

are standardized.

### Timestamp Processing

The original timestamp is converted into a datetime object and used to derive:

* Transaction Date
* Transaction Time
* Transaction Month

### Geolocation Processing

The latitude/longitude field is cleaned and split into separate numeric:

```text
longitude
latitude
```

columns.

---

## 📊 Dashboard Workflow

```text
Raw CSV
   │
   ▼
ETL / Data Cleaning
   │
   ▼
Clean Dataset
   │
   ▼
Streamlit Application
   │
   ├── Main Dashboard
   │      ├── Filters
   │      ├── KPI Cards
   │      └── Metric Comparisons
   │
   └── Visualization Page
          ├── Bar Chart
          ├── Line Chart
          ├── Fraud Pie Chart
          ├── Success Pie Chart
          ├── Transaction Lookup
          └── Date Lookup
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Nifoluwa/Streamlit_Cloud.git

cd Streamlit_Cloud
```

### 2. Create a virtual environment

#### Linux / macOS

```bash
python -m venv venv

source venv/bin/activate
```

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run the Streamlit application using:

```bash
streamlit run app_entry.py
```

Streamlit will provide a local URL, typically:

```text
http://localhost:8501
```

Open the URL in your browser to access the dashboard.

---

## 🧹 Run the ETL Pipeline

Before using a newly supplied raw dataset, run:

```bash
python etl.py
```

This reads:

```text
datasets/transaction_data.csv
```

and generates:

```text
datasets/Clean_data_two.csv
```

The application can then consume the cleaned dataset through the data-loading functions defined in `help.py`.

---

## 📦 Dependencies

The project currently uses:

```text
Babel
pandas
plotly
streamlit
```

Install them with:

```bash
pip install -r requirements.txt
```

---

## 💡 Example Use Cases

This dashboard can be adapted for:

* Financial transaction monitoring
* Payment analytics
* Fraud monitoring
* Business intelligence
* Customer activity analysis
* Transaction performance reporting
* Operational dashboards
* Data analytics portfolios

---

## 🔮 Future Improvements

Potential enhancements include:

* [ ] Add geographic transaction maps
* [ ] Add transaction-volume forecasting
* [ ] Add advanced fraud analytics
* [ ] Add downloadable filtered reports
* [ ] Add CSV/Excel export
* [ ] Add authentication
* [ ] Add database integration
* [ ] Add automated ETL scheduling
* [ ] Add automated data-quality checks
* [ ] Add unit and integration tests
* [ ] Add CI/CD with GitHub Actions
* [ ] Add Docker support
* [ ] Add dashboard screenshots
* [ ] Add deployment documentation
* [ ] Add model-based fraud prediction

---

## 🎯 Learning Objectives

This project demonstrates practical experience with:

* Data cleaning
* ETL pipeline development
* Exploratory data analysis
* Business intelligence
* Interactive dashboard development
* KPI design
* Data visualization
* Streamlit multi-page applications
* Plotly visualization
* Pandas data manipulation
* Application logging
* State management in Streamlit

---

## 👨‍💻 Author

**Kiki Awotile**

GitHub:
https://github.com/Nifoluwa

---


---

## ⭐ Project

If you find this project useful, consider giving it a ⭐ on GitHub.

**Repository:**
https://github.com/Nifoluwa/Streamlit_Cloud

---

### Built with Python 🐍 · Streamlit 🎈 · Pandas 🐼 · Plotly 📊
