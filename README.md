# B142 – Data Integration Project

## Design and Implementation of an Apache Spark-Based Data Integration Solution Using the Brazilian E-Commerce Dataset

## 1. Project Overview

This project develops a big data integration and the analytical processing solution using **Apache Spark and PySpark**. It uses Brazilian E-Commerce Public Dataset provided by Olist to demonstrate how multiple related datasets can be ingested, cleaned, integrated, stored and analysed.

The solution implements a modular Extract, Transform and Load (ETL) pipeline that processes eight CSV datasets and produces two integrated datasets:

- **Order-level dataset:** Contains order information integrated with customer details and aggregated item, payment and review information.
- **Item-level dataset:** Contains individual order item information integrated with product, category translation and seller details.

The integrated datasets are stored in Parquet format and analysed using Spark SQL. Analytical results are exported as CSV reports and visualised using Pandas and Matplotlib.



## 2. Project Objectives

The main objectives are to:

- Load multiple CSV datasets using PySpark.
- Preprocess and clean data to improve consistency and quality.
- Integrate related datasets while preserving their original levels of detail.
- Implement an ETL pipeline using Apache Spark.
- Store processed datasets in Parquet format.
- Perform analytical operations using Spark SQL.
- Export analytical results as CSV files.
- Generate visualisations to communicate business insights.

## 3. Dataset Information

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** [Kaggle – Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The project uses the following eight datasets:

| Dataset | Records | Columns |
|---|---:|---:|
| Customers | 99,441 | 5 |
| Orders | 99,441 | 8 |
| Order Items | 112,650 | 7 |
| Payments | 103,886 | 5 |
| Reviews | 99,224 | 7 |
| Products | 32,951 | 9 |
| Sellers | 3,095 | 4 |
| Category Translations | 71 | 2 |
| **Total** | **550,759** | **47** |

*Note: The total represents the sum of records across the eight source tables, not the number of unique orders or customers.*

The geolocation dataset is excluded from the implementation.

### Dataset Setup

1. Download the dataset from the Kaggle link above.
2. Extract the downloaded archive.
3. Copy the following eight CSV files into the `data/raw/` directory:

```text
olist_customers_dataset.csv
olist_orders_dataset.csv
olist_order_items_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
product_category_name_translation.csv
```


## 4. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.12.9 | Main programming language |
| Apache Spark 3.5.10 | Distributed data processing framework |
| PySpark | Spark integration with Python |
| Spark SQL | Analytical queries and data analysis |
| Java 17 | Java runtime required by Spark |
| Hadoop Windows binaries | Windows environment support |
| Parquet | Storage of integrated datasets |
| Pandas | Loading analytical CSV results |
| Matplotlib | Generating analytical graphs |
| Visual Studio Code | Development environment |

## 5. Project Structure

```text
B142_Data_Integration/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── __init__.py
│   ├── spark_session.py
│   ├── ingestion.py
│   ├── preprocessing.py
│   ├── integration.py
│   ├── etl_pipeline.py
│   ├── analytics.py
│   ├── generate_graphs.py
│   ├── test_preprocessing.py
│   ├── test_integration.py
│   └── test_etl.py
│
├── results/
│   ├── reports/
│   └── graphs/
│
├── main.py
├── requirements.txt
└── README.md
```

## 6. System Architecture

The following diagram illustrates the overall architecture of
Apache Spark-based data integration solution, showing workflow
from raw data ingestion to analytical outputs.

![Apache Spark Data Integration Architecture](docs/architecture.png)


## 7. Installation and Environment Setup

### Prerequisites

Ensure that the following software is installed:

- Python 3.12.9
- Java 17
- Apache Spark 3.5.10 through PySpark
- Visual Studio Code


### Step 1: Install Dependencies

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

### Step 2: Configure Java and Hadoop on Windows

Apache Spark requires a compatible Java environment.

Set the Java environment variable if it is not already configured:

```powershell
$env:JAVA_HOME = "C:\Path\To\Java\jdk-17"
```

For the Windows Hadoop binaries, configure `HADOOP_HOME` to the directory containing the Hadoop `bin` folder:

```powershell
$env:HADOOP_HOME = "C:\hadoop"
$env:PATH = "$env:HADOOP_HOME\bin;$env:PATH"
```

Set the Python interpreter for PySpark:

```powershell
$env:PYSPARK_PYTHON = (Get-Command python).Source
```

The Hadoop binary directory should contain the required Windows support files, including `winutils.exe`.

*Note: Replace the Java path with the actual installation directory on your computer. These PowerShell environment settings apply to the current terminal session.*

## 8. Running the Project

Before execution, confirm that:

- All eight CSV datasets are available in `data/raw/`.
- The required Python dependencies are installed.
- Java and Hadoop environment variables are configured.
- The terminal is opened in the project root directory.

Run the complete pipeline using:

```bash
python main.py
```

The main execution script coordinates the following stages:

| Stage | Operation | Description |
|---|---|---|
| 1 | Data Ingestion | Loads the eight CSV datasets into Spark DataFrames. |
| 2 | Data Preprocessing | Cleans, validates and standardises the source data. |
| 3 | Data Integration | Creates order-level and item-level integrated datasets. |
| 4 | ETL and Parquet Storage | Saves the integrated datasets and verifies them through read-back operations. |
| 5 | Spark SQL Analytics | Executes eight analytical operations and exports CSV reports. |
| 6 | Graph Generation | Produces eight analytical visualisations. |

The Spark session is stopped after successful pipeline execution.

## 9. Data Processing and Integration

### Data Preprocessing

The preprocessing module performs operations including:

- Removal of exact duplicate records.
- Trimming unnecessary whitespace.
- Standardisation of selected text values.
- Preservation of postcode prefixes as five-character strings.
- Handling of missing product categories.
- Validation of review scores.
- Identification of invalid negative financial values.

### Data Integration

Two integrated datasets are generated.

**Order-level dataset**

Each record represents one order and includes:

- Order information.
- Customer information.
- Aggregated order item information.
- Aggregated payment information.
- Aggregated review information.
- Delivery performance metrics.

**Item-level dataset**

Each record represents one order item and includes:

- Order item information.
- Product details.
- Product category information.
- Seller information.

Aggregations are performed before joining relevant datasets to prevent unintended row multiplication.

## 10. Analytical Operations

Spark SQL is used to perform eight analytical operations:

1. Monthly order trends.
2. Revenue by product category.
3. Orders by customer state.
4. Delivery performance.
5. Customer review analysis and distribution.
6. Payment method analysis.
7. Top 10 sellers by revenue.
8. Order status analysis.

The analytical outputs are exported as nine CSV files, including separate customer review summary and review distribution reports.

## 11. Output Files

### Processed Datasets

The integrated datasets are stored in:

```text
data/processed/
├── order_level/
└── item_level/
```

Both datasets are stored in Parquet format.

### Analytical Reports

Nine CSV reports are generated in `results/reports/`:

```text
monthly_order_trends.csv
revenue_by_category.csv
orders_by_state.csv
delivery_performance.csv
customer_review_summary.csv
review_distribution.csv
payment_method_analysis.csv
top_10_sellers.csv
order_status_analysis.csv
```

### Analytical Visualisations

Eight PNG graphs are generated in `results/graphs/`:

```text
01_monthly_order_trends.png
02_revenue_by_category.png
03_orders_by_state.png
04_delivery_performance.png
05_customer_review_distribution.png
06_payment_method_analysis.png
07_top_10_sellers.png
08_order_status_analysis.png
```

## 12. Results Summary

The project generates the following outputs after successful execution:

- Two integrated datasets stored in Parquet format.
- Nine analytical CSV reports.
- Eight analytical visualisations in PNG format.

All generated files are saved in `data/processed/` and `results/` directories.

Detailed analytical findings, visualisations and the project evaluation are presented in project report.


## 13. Repository

The complete source code and project files are available on GitHub:

**GitHub Repository:** [Olist E-Commerce Data Integration](https://github.com/AdityaYadav2026/Olist-Ecommerce-Data-Integration)

## 14. Project Information

- **Project:** B142 – Data Integration Project
- **Project Title:** Design and Implementation of an Apache Spark-Based Data Integration Solution Using the Brazilian E-Commerce Dataset
- **Dataset:** Brazilian E-Commerce Public Dataset by Olist
- **Technologies:** Python, Apache Spark, PySpark and Spark SQL
- **Development Environment:** Visual Studio Code
---


