# SQL-projekt

Projektet analyserar försäljning i databasen AdventureWorks2025 med SQL, Python och Jupyter Notebook.

## Filer

- `notebooks/SQL_FinalProject.ipynb` - analyser, kontroller och visualiseringar.
- `adventureworks_analysis.py` - databasanslutning och återanvändbara analysfunktioner.
- `data/analysis.sql` - SQL för G-analyserna.
- `requirements.txt` - Pythonpaket.
- `output/` - CSV-filer och PNG-diagram.

## Förberedelser

1. Återställ `AdventureWorks2025.bak` i SQL Server.
2. Installera paketen i notebookens Pythonmiljö:
   ```python
   %pip install -r requirements.txt
   ```
3. Installera en Microsoft ODBC-drivrutin som stöds av SQL Server.
4. Öppna [notebooks/SQL_FinalProject.ipynb](notebooks/SQL_FinalProject.ipynb), kontrollera `SERVER`, `AUTH` och `DATABASE`, och kör alla celler.

De faktiska sökvägarna i detta repository är `notebooks/SQL_FinalProject.ipynb` och `data/analysis.sql`.

Windows-autentisering används som standard. För SQL-autentisering sätts `AUTH = "sql"` och `USERNAME`; lösenordet anges vid körning.

```python
SERVER = r".\SQLEXPRESS"
PORT = None
AUTH = "windows"
USERNAME = ""
DATABASE = "AdventureWorks2025"
DRIVER = "ODBC Driver 18 for SQL Server"
TRUST_LOCAL_CERTIFICATE = True
```

`TRUST_LOCAL_CERTIFICATE = True` används bara för lokal utveckling med ett självsignerat certifikat.

## Antaganden

- Försäljningsbeloppet hämtas från `Sales.SalesOrderDetail.LineTotal`.
- Datum hämtas från `Sales.SalesOrderHeader.OrderDate`.
- Start- och slutdatum kan ändras i notebooken. Slutdatum är exklusive.
- Regioner hämtas från `Sales.SalesTerritory.Name`.
- Månadsperioder visas som `YYYY-MM`.

## Resultat

Notebooken sparar tabeller och diagram i `output/`:

- försäljning per huvudkategori;
- försäljning per månad;
- försäljning och antal unika kunder per region;
- rapport och jämförelse för valda perioder.

## Kontroller

- Totalen från orderrader jämförs med orderhuvuden och regionerna.
- Saknade eller extra regioner kontrolleras.
- Saknad kategori i en period visas som noll i `compare_periods`.

Kör notebooken från början innan den lämnas in.
