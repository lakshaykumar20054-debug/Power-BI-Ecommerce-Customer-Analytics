# E-Commerce Customer & Sales Analytics (Power BI)

**Tools:** Power BI Desktop, Power Query, DAX, Python (data preparation).

## Dataset and provenance
This project uses the **UCI Online Retail** dataset (541,909 transaction lines; 1 Dec 2010–9 Dec 2011), published by the UCI Machine Learning Repository under CC BY 4.0. DOI: https://doi.org/10.24432/C5BW33. The dataset represents a UK-based non-store online retailer.

The small `ecommerce_orders.csv` in the repository is a **demo/template only**. It is not the UCI dataset and must not be used to report findings. Run `python prepare_data.py` to download the genuine UCI workbook and export `data/online_retail.csv`.

## Prepare data
```bash
python -m pip install -r requirements.txt
python prepare_data.py
``

In Power BI Desktop, use `PowerQuery/LoadOnlineRetail.pq` (edit the local file path first) or import `data/online_retail.csv`. Use `Retail` as the table name for the measures in `measures.dax`.

## Analysis
- Revenue by month, country and product
- Orders and identified customers
- Units sold and average order value
- Cancellation monitoring and data quality

**Important:** Revenue is not profit. The source does not contain product cost. CustomerID is pseudonymous; only aggregate analysis should be performed.

## Report status
The repository contains data preparation code, Power Query, DAX and a report design guide. A native `.pbix` file and verified Power BI screenshots are **not included yet**; create and save the report in Power BI Desktop after loading the source data.
