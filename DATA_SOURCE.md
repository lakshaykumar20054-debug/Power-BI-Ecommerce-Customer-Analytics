# Dataset source and provenance

- Original publisher: UCI Machine Learning Repository
- Dataset: Online Retail, dataset ID 352
- DOI: https://doi.org/10.24432/C5BW33
- Official landing page: https://archive.ics.uci.edu/dataset/352/online+retail
- Licence: CC BY 4.0; retain attribution and licence link.
- UCI reports 541,909 transaction line items dated 2010-12-01 through 2011-12-09.
- The tracked `ecommerce_orders.csv` is a small synthetic demonstration template, **not** a sample extracted from UCI. Do not use it for project findings.
- `prepare_data.py` downloads the official UCI Excel workbook and exports the full source rows to `data/online_retail.csv`.
- Raw cancellations, negative quantities and missing CustomerID values are retained in the raw export. Apply documented filters in analysis rather than silently modifying the source.
- Do not attempt to identify customers from CustomerID; use aggregate analysis.

Citation: Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33
