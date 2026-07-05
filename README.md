# 📊 Sales Performance Dashboard & Excel Automation

> **An end-to-end Data Analytics & Automation project demonstrating ETL, SQL Analytics, REST API Integration, Advanced Excel Dashboarding, and Python Automation.**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![SQL](https://img.shields.io/badge/SQL-SQLite-green)
![Excel](https://img.shields.io/badge/Excel-Advanced-success)
![ETL](https://img.shields.io/badge/ETL-Automation-orange)
![REST API](https://img.shields.io/badge/API-REST-red)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📸 Project Overview

This project simulates a real-world **Sales Analytics & Reporting System** similar to those used by Automation & Data Analysts.

The pipeline automatically:

- Generates synthetic business data
- Cleans and validates datasets
- Loads data into SQLite
- Executes business SQL analytics
- Generates formatted Excel reports
- Creates an executive Excel dashboard
- Integrates external product metadata using a REST API

The objective is to demonstrate practical skills in **Python, SQL, Excel Automation, Business Intelligence, ETL, and Reporting**.

---

# 🏗 Project Architecture

<img width="1536" height="1024" alt="Architecture" src="https://github.com/user-attachments/assets/f941b3f6-8d4b-4b53-bf5e-561b350c8904" />


---

# 🔄 End-to-End Workflow

```text
Generate Sample Data
        │
        ▼
Data Cleaning & Validation
        │
        ▼
SQLite Database
        │
        ▼
Business SQL Analytics
        │
        ▼
Excel Report Generation
        │
        ▼
Excel Formatting
        │
        ▼
Executive Dashboard
        │
        ▼
Business Insights
```

---

# 📁 Project Structure

```text
Sales-Performance-Dashboard
│
├── api/
│   ├── api_fetch.py
│   └── api_products.csv
│
├── dashboard/
│   ├── Sales Dashboard.xlsx
│   ├── dashboard_preview.png
│   └── PowerQuerySteps.md
│
├── data/
│   ├── generate_data.py
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── regions.csv
│   ├── clean_orders.csv
│   ├── clean_customers.csv
│   └── clean_products.csv
│
├── database/
│   └── sales.db
│
├── docs/
│   ├── PROJECT_ARCHITECTURE.md
│   ├── ETL_PIPELINE.md
│   ├── DATABASE_SCHEMA.md
│   ├── EXCEL_DASHBOARD.md
│   ├── API_INTEGRATION.md
│   ├── AUTOMATION.md
│   └── BUSINESS_INSIGHTS.md
│
├── images/
│   ├── architecture.png
│   ├── workflow.png
│   ├── dashboard_preview.png
│   └── project_flow.png
│
├── python/
│   ├── automate_excel.py
│   ├── clean_data.py
│   ├── create_dashboard.py
│   ├── generate_report.py
│   └── utils.py
│
├── reports/
│
├── sql/
│   ├── create_tables.sql
│   ├── load_data.py
│   ├── analysis_queries.sql
│   └── export_reports.py
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 🚀 Features

- ✅ Automated ETL Pipeline
- ✅ Synthetic Sales Data Generation
- ✅ Data Cleaning & Validation
- ✅ SQLite Database Design
- ✅ Business SQL Analytics
- ✅ Automated Excel Reports
- ✅ Executive Excel Dashboard
- ✅ REST API Integration
- ✅ KPI Reporting
- ✅ Business Intelligence
- ✅ Python Automation
- ✅ End-to-End Workflow

---

# 🛠 Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Database | SQLite |
| Query Language | SQL |
| Excel Automation | OpenPyXL |
| API | REST API |
| Dashboard | Microsoft Excel |
| Version Control | Git & GitHub |

---

# 📂 Dataset

## Customers

- Customer ID
- Name
- Gender
- Age
- City
- Region
- Signup Date

**Rows:** 5,000

---

## Orders

- Order ID
- Customer ID
- Product ID
- Quantity
- Unit Price
- Discount
- Revenue
- Order Date
- Sales Channel
- Payment Method

**Rows:** 100,000

---

## Products

- Product ID
- Product Name
- Category
- Brand
- Cost
- Selling Price

**Rows:** 200

---

## Regions

- Region
- Manager
- Target Sales

**Rows:** 10

---

# 🔄 ETL Pipeline

## 1️⃣ Extract

- CSV Files
- REST API

## 2️⃣ Transform

- Missing Value Handling
- Duplicate Removal
- Invalid Date Validation
- Revenue Calculation
- Category Validation
- Outlier Detection

## 3️⃣ Load

Load cleaned datasets into SQLite.

---

# 📊 SQL Analytics

The project performs business analysis including:

- Total Revenue
- Profit
- Monthly Revenue
- Regional Performance
- Category Performance
- Brand Performance
- Customer Retention
- Average Order Value
- Top Products
- Sales Channel Analysis

---

# 📈 Excel Dashboard

The dashboard includes:

### KPI Cards

- Total Revenue
- Total Profit
- Total Orders
- Total Customers
- Average Order Value

### Charts

- Monthly Revenue Trend
- Regional Revenue
- Category Revenue
- Product Performance
- Sales Channel Analysis

### Excel Features

- Pivot Tables
- Pivot Charts
- Power Query
- Conditional Formatting
- XLOOKUP
- INDEX-MATCH
- SUMIFS
- COUNTIFS
- Timeline
- Slicers
- Named Ranges

---

# 🤖 Automation

Run the complete pipeline with a single command.

```bash
python python/generate_report.py
```

Pipeline Flow

```text
Generate Data
      │
      ▼
Clean Data
      ▼
SQLite
      ▼
SQL Analytics
      ▼
Generate Reports
      ▼
Format Reports
      ▼
Create Dashboard
```

---

# 🌐 REST API Integration

External product metadata is fetched using the DummyJSON Products API.

Retrieved attributes include:

- Brand
- Category
- Rating
- Price

The API data is merged into the local product dataset before reporting.

---

# 📊 Dashboard Preview

<img width="849" height="830" alt="Dashboard" src="https://github.com/user-attachments/assets/a03281af-b6b2-4c53-8c9d-ea57d6fba767" />




---

# 📌 Business Insights

The dashboard helps answer key business questions such as:

- Which regions generate the highest revenue?
- What are the top-performing products?
- Which sales channels drive the most revenue?
- What is the Average Order Value?
- Which brands contribute the most revenue?
- Which customers are repeat buyers?
- How does revenue trend over time?

---

# 📄 Documentation

Detailed documentation is available in the **docs/** folder.

- PROJECT_ARCHITECTURE.md
- ETL_PIPELINE.md
- DATABASE_SCHEMA.md
- EXCEL_DASHBOARD.md
- API_INTEGRATION.md
- AUTOMATION.md
- BUSINESS_INSIGHTS.md

---

# 💻 Installation

Clone the repository

```bash
git clone https://github.com/Sauravdas007/Sales-Performance-Dashboard.git
```

Move into the project directory

```bash
cd Sales-Performance-Dashboard
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the complete pipeline

```bash
python python/generate_report.py
```

---

# 📈 Skills Demonstrated

- Python Programming
- Data Cleaning
- ETL Development
- SQL Analytics
- SQLite Database
- Excel Automation
- Dashboard Development
- Business Intelligence
- Reporting Automation
- REST API Integration
- KPI Reporting
- Data Visualization

---

# 📌 Future Improvements

- Power BI Dashboard
- PostgreSQL Support
- Scheduled Automation
- Email Report Delivery
- Cloud Deployment
- Streamlit Dashboard
- Machine Learning Sales Forecasting

---

# 👨‍💻 Author

**Saurav Das**

- Data Engineering
- Cloud Analytics
- Data Science

GitHub: https://github.com/Sauravdas007/

LinkedIn: https://www.linkedin.com/in/saurav-das-894046267/

---

# 📜 License

This project is licensed under the MIT License.

---

⭐ **If you found this project useful, consider giving it a star!**
