# E-Commerce Customer Analytics — Power BI Build Guide

Import `ecommerce_orders.csv` and name the table `Data`. Load `PowerQuery/TransformData.pq` for type conversion and text cleanup. Create the measures in `measures.dax`.

## Suggested report pages
1. **Sales Overview:** Orders, Customers, Revenue and Average Order Value.
2. **Customer Segments:** Orders and revenue by Segment; customer counts by segment.
3. **Product & Returns:** Revenue by Category, returned orders and Return Rate.

## Visuals and slicers
Use KPI cards, a monthly revenue line chart, category bar chart, segment donut chart and a detail table. Add slicers for Order_Date, Segment, Category and Payment_Method.

## Validation
Confirm Returned values are coded as Yes/No. Check that Order_Value is numeric/currency and Order_Date is a date. Use a dedicated Date table if adding time-intelligence measures.

The dataset is synthetic. The HTML/CSS page is a portfolio preview, not a native interactive Power BI report; save the finished PBIX from Power BI Desktop.
