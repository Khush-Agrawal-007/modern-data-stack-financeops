# Phase 1 Data Profiling Report

## Dataset Overview
- **File Name:** Online_Retail.xlsx
- **Shape:** 541909 rows, 8 columns

## Column Validation
- **Missing Expected Columns:** None
- **Extra Columns:** None

## Data Quality Metrics
- **Duplicate Rows:** 5268
- **Date Range:** 2010-12-01 08:26:00 to 2011-12-09 12:50:00
- **Cancelled Invoices (Starts with 'C'):** 9288
- **Rows with Negative Quantity:** 10624
- **Rows with Zero or Negative UnitPrice:** 2517

## Missing Value Summary
- **Missing CustomerID:** 135080 (24.93%)

```
InvoiceNo           0
StockCode           0
Description      1454
Quantity            0
InvoiceDate         0
UnitPrice           0
CustomerID     135080
Country             0
```

## Top 10 Countries by Row Count
- United Kingdom: 495478
- Germany: 9495
- France: 8557
- EIRE: 8196
- Spain: 2533
- Netherlands: 2371
- Belgium: 2069
- Switzerland: 2002
- Portugal: 1519
- Australia: 1259

## Top 10 Products by Quantity
- 22197: 56450
- 84077: 53847
- 85099B: 47363
- 85123A: 38830
- 84879: 36221
- 21212: 36039
- 23084: 30646
- 22492: 26437
- 22616: 26315
- 21977: 24753

## Initial Observations & Next Steps
- The data contains missing CustomerIDs and cancelled invoices which need to be handled during dbt staging.
- Negative quantities and invalid prices require filtering or adjustment in the pipeline.
- Next Step (Phase 2): Set up PostgreSQL and ingest the raw data.
