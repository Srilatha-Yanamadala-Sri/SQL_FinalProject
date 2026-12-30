/* Standalone G analyses for AdventureWorks2025 */

-- 1. Sales by top-level product category
SELECT COALESCE(pc.Name, 'Missing category') AS Category,
       SUM(CAST(sod.LineTotal AS decimal(38,4))) AS SalesAmount
FROM Sales.SalesOrderDetail AS sod
LEFT JOIN Production.Product AS p ON p.ProductID = sod.ProductID
LEFT JOIN Production.ProductSubcategory AS ps ON ps.ProductSubcategoryID = p.ProductSubcategoryID
LEFT JOIN Production.ProductCategory AS pc ON pc.ProductCategoryID = ps.ProductCategoryID
GROUP BY pc.Name
ORDER BY SalesAmount DESC;

-- 2. Sales by calendar month. Replace dates for the required period.
SELECT FORMAT(h.OrderDate, 'yyyy-MM') AS Period,
       SUM(CAST(d.LineTotal AS decimal(38,4))) AS SalesAmount
FROM Sales.SalesOrderHeader AS h
JOIN Sales.SalesOrderDetail AS d ON d.SalesOrderID = h.SalesOrderID
WHERE h.OrderDate >= '20240101' AND h.OrderDate < '20250101'
GROUP BY FORMAT(h.OrderDate, 'yyyy-MM')
ORDER BY Period;

-- 3. Sales and unique customers by territory/region
SELECT COALESCE(t.Name, 'Missing region') AS Region,
       SUM(CAST(d.LineTotal AS decimal(38,4))) AS SalesAmount,
       COUNT(DISTINCT h.CustomerID) AS UniqueCustomerCount
FROM Sales.SalesOrderHeader AS h
JOIN Sales.SalesOrderDetail AS d ON d.SalesOrderID = h.SalesOrderID
LEFT JOIN Sales.SalesTerritory AS t ON t.TerritoryID = h.TerritoryID
GROUP BY t.Name
ORDER BY SalesAmount DESC;

-- Controls
SELECT SUM(CAST(LineTotal AS decimal(38,4))) AS DetailTotal
FROM Sales.SalesOrderDetail;

SELECT SUM(CAST(SubTotal AS decimal(38,4))) AS HeaderTotal
FROM Sales.SalesOrderHeader;

SELECT COUNT(*) AS RegionRows
FROM Sales.SalesTerritory;
