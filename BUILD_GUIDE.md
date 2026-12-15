# Power BI build guide — E-Commerce Customer Analytics

## Source
UCI Online Retail (ID 352), CC BY 4.0: https://archive.ics.uci.edu/dataset/352/online+retail (DOI: https://doi.org/10.24432/C5BW33). Use the full source workbook. It contains historical invoice lines from 2010–2011.

## Power Query steps
1. Get Data > Excel > Online Retail.xlsx > Online Retail sheet.
2. Set InvoiceDate Date/Time; Quantity Whole Number; UnitPrice Decimal Number; CustomerID Whole Number (nullable).
3. Add Revenue = Quantity * UnitPrice.
4. Duplicate/reference the raw query. Filter cancelled InvoiceNo values beginning C, Quantity <= 0, UnitPrice <= 0 and invalid dates out of the Sales query.
5. Keep null CustomerID sales for revenue totals; customer measures count nonblank IDs only.
6. Create a calendar table and relate Calendar[Date] to Sales[InvoiceDate] (date-only key).

## DAX starter
See measures.dax. Confirm table/column names before pasting.
## Report pages
Overview: Revenue, Orders, Identified Customers, Units, Average Order Value and monthly trend.
Products: Top products by revenue/units.
Customers: repeat customers and customer-level revenue.
Geography: country revenue and order counts.

**Metric caveat:** Revenue is Quantity × UnitPrice. The source has no cost field; do not label revenue as profit.
**Delivery status:** This repository contains the dataset guidance and starter assets. A native .pbix still must be assembled, saved and visually tested in Power BI Desktop.
