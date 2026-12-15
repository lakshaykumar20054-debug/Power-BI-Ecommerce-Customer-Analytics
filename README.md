# E-Commerce Customer & Sales Analytics (Power BI)

**Tools:** Power BI Desktop, Power Query, DAX, Python.

## Genuine dataset and provenance
UCI Online Retail, 541,909 transaction lines (1 Dec 2010–9 Dec 2011), UCI Machine Learning Repository, CC BY 4.0. DOI: https://doi.org/10.24432/C5BW33.

The verified source CSV is generated as data/online_retail.csv by prepare_data.py and published by GitHub Actions. The small ecommerce_orders.csv is demo/template data only; do not use it for findings.

## Prepare / refresh
Install requirements with python -m pip install -r requirements.txt, then run python prepare_data.py.
Import data/online_retail.csv in Power BI and name the table Retail. The Power Query and DAX starter files are in this repository.

## Report pages
1. Executive overview — sales, orders, customers and units.
2. Sales trends — monthly revenue and order patterns.
3. Product and country — top products and geographic mix.
4. Returns and quality — cancellations, missing customer IDs and non-positive lines.

## Metric integrity
Revenue = Quantity × UnitPrice. This source has no cost field, so revenue is not profit. CustomerID is pseudonymous; report aggregate patterns only.

## Delivery status
The source data pipeline, CSV, Power Query and DAX are provided. A native PBIX report must still be assembled and saved in Power BI Desktop; no unverified PBIX is claimed.
