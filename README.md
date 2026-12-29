# SQL Final Project

This repository contains the final AdventureWorks2025 SQL/Python project.

## Contents

- `notebooks/SQL_FinalProject.ipynb` - main notebook containing the analyses, controls, and VG work.
- `adventureworks_analysis.py` - reusable connection, SQL, reporting, and chart code.
- `data/analysis.sql` - standalone SQL for the three G analyses and useful control queries.
- `requirements.txt` - Python packages used by the notebook.
- `output/` - generated CSV tables and PNG charts.

The supplied `Anslutning SQL.ipynb` and database backups are stored in the parent folder.

## Setup

1. Restore `AdventureWorks2025.bak` on SQL Server.
2. In the notebook, run:
   ```python
   %pip install -r requirements.txt
   ```
   Alternatively install from a terminal using the notebook environment.
3. Install a compatible Microsoft ODBC SQL Server driver.
4. Open `SQL_FinalProject.ipynb`, set `SERVER`, `AUTH`, and `DATABASE`, then run all cells.

Windows authentication is the default. For SQL authentication, set `AUTH = "sql"` and `USERNAME`, and enter the password when prompted.

```python
SERVER = r".\SQLEXPRESS"
PORT = None
AUTH = "windows"
USERNAME = ""
DATABASE = "AdventureWorks2025"
DRIVER = "ODBC Driver 18 for SQL Server"
TRUST_LOCAL_CERTIFICATE = True
```

Set `TRUST_LOCAL_CERTIFICATE = True` only for a local/development SQL Server using a self-signed certificate.

Open [SQL_FinalProject.ipynb](notebooks/SQL_FinalProject.ipynb), select a Python/Jupyter kernel, and run **Run All**.
The notebook code cells must be Python cells; do not select a SQL/MSSQL connection as the notebook kernel.

## Data/period assumptions

- Sales amount is `Sales.SalesOrderDetail.LineTotal`.
- Dates are read from `Sales.SalesOrderHeader.OrderDate`.
- Analysis 2 has configurable start/end dates. The assignment examples are January 1-February 1 and January 1-February 28/29; use `A_START`, `A_END`, `B_START`, and `B_END` in the notebook.
- Regions use `Sales.SalesTerritory.Name`.
- Monthly periods are `YYYY-MM`.
- The supplied restored database contains 2022-2025 data; the notebook defaults to 2024 examples.

## Outputs

The notebook writes tables and charts to `output/` and prints control totals in the session. Result tables include:

- sales by top-level product category;
- monthly sales;
- sales and unique customer counts by region;
- region-control comparison;
- optional period report and comparison; and
- VG report function output.

## Validation

- SQL control totals are compared with Python totals.
- Month-over-month and region totals are checked for missing/extra categories.
- `NaN`/missing period values are converted to zero in `compare_periods` because a missing category in a period is represented as no sales; this conversion is explicit.

## Submission

Submit the repository/notebook and include the notebook in `notebooks/`, the SQL file in `data/`, the Python helper module, README and generated `output/` folder.
Database backups need not be committed if the submission system has a separate file-size limit.
