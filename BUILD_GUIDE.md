# Power BI build guide — E-Commerce Customer Analytics

## Source
Use the full UCI Online Retail dataset (541,909 historical invoice lines, 2010–2011), CC BY 4.0. DOI: https://doi.org/10.24432/C5BW33. Run `python prepare_data.py` to download the official workbook and create `data/online_retail.csv`. The tracked `ecommerce_orders.csv` is only a synthetic demo template.

## Power Query
1. Run the preparation script and open Power BI Desktop.
2. Use `PowerQuery/LoadOnlineRetail.pq`; replace the local file path, or import `data/online_retail.csv`.
3. Name the loaded table `Retail`; retain original field names (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country).
4. Set InvoiceDate to Date/Time, Quantity to Whole Number, UnitPrice to Decimal Number and CustomerID to Text/nullable.
5. Create a date-only calendar relationship to InvoiceDate if you add a Calendar table.

## DAX and report pages
Use `measures.dax` with the table named `Retail`.
- Overview: Net Sales, Order Count, Identified Customers, Units Sold and Average Order Value.
- Trends: monthly net sales and order counts.
- Products: top products by net sales and units.
- Geography: country net sales and orders.

**Metric caveat:** Revenue is Quantity × UnitPrice. The source has no cost field; do not label revenue as profit. Cancellations and non-positive lines are excluded from positive sales measures.
**Delivery status:** Starter files are committed. A native .pbix still must be assembled and visually tested in Power BI Desktop.
