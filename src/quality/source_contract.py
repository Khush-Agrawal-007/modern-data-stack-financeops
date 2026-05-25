"""
Source contract for the raw Online_Retail dataset.
"""

EXPECTED_FILE_NAME = "Online_Retail.xlsx"

EXPECTED_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]

# Conceptual data types
EXPECTED_DTYPES = {
    "InvoiceNo": "string",
    "StockCode": "string",
    "Description": "string",
    "Quantity": "numeric",
    "InvoiceDate": "datetime",
    "UnitPrice": "numeric",
    "CustomerID": "string",
    "Country": "string"
}
