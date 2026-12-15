# E-Commerce Customer Analytics

**Tool:** Power BI  
**Project type:** POWER BI DASHBOARD

## Overview
Understand customer segments, order value, repeat purchases, payment methods and product category performance.

## Dataset
- File: `ecommerce_orders.csv`
- Records: 30 illustrative sample rows
- Fields: `Order_ID`, `Order_Date`, `Customer_ID`, `Segment`, `Category`, `Order_Value`, `Payment_Method`, `Returned`

> The dataset is synthetic and created for learning and portfolio demonstration. It does not contain real personal, employee, financial-account or patient records.

## Suggested workflow
1. Import the CSV into Power BI.
2. Check data types, missing values and duplicate records.
3. Create summary measures and group-level comparisons.
4. Explore trends, categories and outliers.
5. Build a clear dashboard or analytical report.
6. Write business observations and practical recommendations supported by the data.

## Preview
Open [the project page](index.html) to view the responsive HTML/CSS project overview.

## Repository structure
- `ecommerce_orders.csv` — sample dataset
- `index.html` — project overview page
- `styles.css` — responsive dark-theme styling
- Additional analysis guide or scripts are included where applicable.

## Author
Lakshay Kumar · [GitHub](https://github.com/lakshaykumar20054-debug) · [Portfolio](https://lakshaykumar20054-debug.github.io/)


## Power Query setup
A reusable Power Query M script is included at [PowerQuery/TransformData.pq](PowerQuery/TransformData.pq). In Power BI Desktop, choose **Home → New Source → Blank Query → Advanced Editor**, paste the script, and select **Done**. The query reads the sample CSV from this public GitHub repository and applies basic text cleanup and data types. Refresh requires an internet connection.

## Report file status
This repository contains the sample data, reusable query, and project guidance. The HTML/CSS page is a portfolio preview, not an interactive Power BI report. A native PBIX report still needs to be assembled and saved in Power BI Desktop using the included assets.



## Genuine public dataset (UCI Online Retail)
Use `data/online_retail_sample_1000.csv` (1,000 source rows) for this analysis. The earlier `ecommerce_orders.csv` was a synthetic demo dataset and must not be described as real. Source, licence, attribution and sample scope are in `DATA_SOURCE.md`. The source has invoice, product, quantity, date, price, customer ID and country fields; it does not contain payment method or customer demographic fields.
