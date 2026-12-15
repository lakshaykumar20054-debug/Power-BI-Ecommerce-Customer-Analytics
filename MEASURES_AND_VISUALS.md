# E-Commerce Customer & Sales Analytics — Power BI Build Guide

Run `python prepare_data.py` to download the official UCI Online Retail workbook and create `data/online_retail.csv`. The small root `ecommerce_orders.csv` is a synthetic template only and must not be used for findings.

In Power BI Desktop, use `PowerQuery/LoadOnlineRetail.pq` after changing the local path, or import `data/online_retail.csv`. Name the table `Retail` and create measures from `measures.dax`.

## Suggested report pages
1. **Executive Overview:** Net Sales, Order Count, Identified Customers, Average Order Value.
2. **Monthly Trends:** Net sales and order count by month.
3. **Product Performance:** Revenue and units by product description/stock code.
4. **Country Analysis:** Revenue and orders by country.

## Filters and validation
Add date, country and product slicers. Exclude cancellations and non-positive sales lines from positive sales measures, but keep them visible in data-quality checks. Revenue is not profit because the source contains no product-cost field. CustomerID is pseudonymous; report only aggregates.
