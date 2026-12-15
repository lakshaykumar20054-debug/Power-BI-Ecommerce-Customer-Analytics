# Power BI build notes

Import ecommerce_orders.csv and rename the table to `Data`.

```dax
Total Records = COUNTROWS(Data)
Unique Visits or Orders = DISTINCTCOUNT(Data[Order_ID])
Average Value = AVERAGE(Data[Order_Value])
```

Suggested visuals: KPI cards, monthly trend, category/department bar chart, segment breakdown, and slicers for date and category. Create a proper Date table for time intelligence.
