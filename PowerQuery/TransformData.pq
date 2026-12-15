// Power Query M — Power-BI-Ecommerce-Customer-Analytics
// In Power BI Desktop: Home > New Source > Blank Query > Advanced Editor.
// Paste this script. It reads the public sample CSV from this repository.
// Refresh requires an internet connection and a public repository.

let
    Source = Csv.Document(
        Web.Contents("https://raw.githubusercontent.com/lakshaykumar20054-debug/Power-BI-Ecommerce-Customer-Analytics/main/ecommerce_orders.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    TrimmedText = Table.TransformColumns(PromotedHeaders, {
        {"Segment", Text.Trim, type text}, {"Category", Text.Trim, type text},
        {"Payment_Method", Text.Trim, type text}
    }),
    TypedColumns = Table.TransformColumnTypes(TrimmedText, {
        {"Order_ID", type text}, {"Order_Date", type date}, {"Customer_ID", type text},
        {"Order_Value", Currency.Type}, {"Returned", type text}
    }),
    CleanRows = Table.SelectRows(TypedColumns, each [Order_ID] <> null and [Order_ID] <> "")
in
    CleanRows
