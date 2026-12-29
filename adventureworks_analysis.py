"""Reusable SQL and Python analyses for the AdventureWorks2025 assignment."""

from getpass import getpass
from pathlib import Path
import re

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


def make_engine(server, port=None, auth="windows", username="", database="AdventureWorks2025",
                driver="ODBC Driver 18 for SQL Server", trust_local_certificate=False):
    auth = auth.strip().lower()
    options = {
        "driver": driver,
        "Encrypt": "yes",
        "TrustServerCertificate": "yes" if trust_local_certificate else "no",
    }
    credentials = {}
    if auth == "windows":
        options["Trusted_Connection"] = "yes"
    elif auth == "sql":
        if not username.strip():
            raise ValueError("username is required for SQL authentication")
        credentials = {"username": username.strip(), "password": getpass("SQL password: ")}
    else:
        raise ValueError('auth must be "windows" or "sql"')

    url = URL.create(
        "mssql+pyodbc",
        host=server.strip(),
        port=port,
        database=database,
        query=options,
        **credentials,
    )
    return create_engine(url)


def read_sql(engine, statement, params=None):
    with engine.connect() as connection:
        return pd.read_sql(text(statement), connection, params=params)


CATEGORY_SALES_SQL = """
SELECT
    COALESCE(pc.Name, 'Unknown') AS Category,
    SUM(CAST(sod.LineTotal AS decimal(38, 4))) AS SalesAmount
FROM Sales.SalesOrderDetail AS sod
LEFT JOIN Production.Product AS p ON p.ProductID = sod.ProductID
LEFT JOIN Production.ProductSubcategory AS ps ON ps.ProductSubcategoryID = p.ProductSubcategoryID
LEFT JOIN Production.ProductCategory AS pc ON pc.ProductCategoryID = ps.ProductCategoryID
GROUP BY pc.Name
"""

MONTHLY_SALES_SQL = """
SELECT
    FORMAT(h.OrderDate, 'yyyy-MM') AS Period,
    SUM(CAST(d.LineTotal AS decimal(38, 4))) AS SalesAmount
FROM Sales.SalesOrderHeader AS h
JOIN Sales.SalesOrderDetail AS d ON d.SalesOrderID = h.SalesOrderID
WHERE h.OrderDate >= :start_date AND h.OrderDate < :end_date
GROUP BY FORMAT(h.OrderDate, 'yyyy-MM')
"""

REGION_SALES_SQL = """
SELECT
    COALESCE(t.Name, 'Unknown') AS Region,
    SUM(CAST(d.LineTotal AS decimal(38, 4))) AS SalesAmount,
    COUNT(DISTINCT h.CustomerID) AS UniqueCustomerCount
FROM Sales.SalesOrderHeader AS h
JOIN Sales.SalesOrderDetail AS d ON d.SalesOrderID = h.SalesOrderID
LEFT JOIN Sales.SalesTerritory AS t ON t.TerritoryID = h.TerritoryID
GROUP BY t.Name
"""


def analyze_category(engine):
    result = read_sql(engine, CATEGORY_SALES_SQL)
    result["SalesAmount"] = pd.to_numeric(result["SalesAmount"], errors="coerce")
    return result.sort_values("SalesAmount", ascending=False).reset_index(drop=True)


def analyze_months(engine, start_date="2024-01-01", end_date="2025-01-01"):
    result = read_sql(
        engine,
        MONTHLY_SALES_SQL,
        {"start_date": start_date, "end_date": end_date},
    )
    result["SalesAmount"] = pd.to_numeric(result["SalesAmount"], errors="coerce")
    return result.sort_values("Period").reset_index(drop=True)


def analyze_regions(engine):
    result = read_sql(engine, REGION_SALES_SQL)
    result["SalesAmount"] = pd.to_numeric(result["SalesAmount"], errors="coerce")
    result["UniqueCustomerCount"] = pd.to_numeric(result["UniqueCustomerCount"], errors="coerce")
    return result.sort_values(["SalesAmount", "Region"], ascending=[False, True]).reset_index(drop=True)


def period_report(engine, start_date, end_date):
    """VG report: sales and category definitions for an arbitrary inclusive/exclusive period."""
    sql = """
    SELECT
        COALESCE(pc.Name, 'Unknown') AS Category,
        SUM(CAST(d.LineTotal AS decimal(38, 4))) AS SalesAmount
    FROM Sales.SalesOrderHeader AS h
    JOIN Sales.SalesOrderDetail AS d ON d.SalesOrderID = h.SalesOrderID
    LEFT JOIN Production.Product AS p ON p.ProductID = d.ProductID
    LEFT JOIN Production.ProductSubcategory AS ps ON ps.ProductSubcategoryID = p.ProductSubcategoryID
    LEFT JOIN Production.ProductCategory AS pc ON pc.ProductCategoryID = ps.ProductCategoryID
    WHERE h.OrderDate >= :start_date AND h.OrderDate < :end_date
    GROUP BY pc.Name
    """
    result = read_sql(engine, sql, {"start_date": start_date, "end_date": end_date})
    result["SalesAmount"] = pd.to_numeric(result["SalesAmount"], errors="coerce")
    return result.sort_values("SalesAmount", ascending=False).reset_index(drop=True)


def compare_periods(engine, period_a_start, period_a_end, period_b_start, period_b_end):
    a = period_report(engine, period_a_start, period_a_end).rename(columns={"SalesAmount": "PeriodA"})
    b = period_report(engine, period_b_start, period_b_end).rename(columns={"SalesAmount": "PeriodB"})
    comparison = a.merge(b, on="Category", how="outer").fillna({"PeriodA": 0, "PeriodB": 0})
    comparison["Difference"] = comparison["PeriodB"] - comparison["PeriodA"]
    return comparison.sort_values("Difference", ascending=False).reset_index(drop=True)


def safe_filename(value):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", str(value)).strip("_")


def save_table_and_chart(table, name, output_dir="output", y="SalesAmount", kind="bar"):
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    table.to_csv(output / f"{safe_filename(name)}.csv", index=False)

    multiple_series = isinstance(y, (list, tuple))
    ax = table.plot(kind=kind, x=table.columns[0], y=y, legend=multiple_series)
    ax.set_title(name.replace("_", " ").title())
    ax.set_ylabel("Sales amount" if y == "SalesAmount" or multiple_series else str(y))
    ax.figure.tight_layout()
    ax.figure.savefig(output / f"{safe_filename(name)}.png")
