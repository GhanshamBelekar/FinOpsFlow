
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")

print("Calculating Unit Economics...")

#Calculate cost per user, transaction,customer and API call

con.execute("""
    CREATE OR REPLACE TABLE unit_economics_metrics AS

    SELECT
        Date,
        ProviderName,
        BillingCurrency,
        DailyCloudCost,
        ActiveUsers,
        Transactions,
        ActiveCustomers,
        ApiCalls,

        ROUND(
            DailyCloudCost / IFNULL(ActiveUsers, 0), 4
        ) AS CostPerActiveUser,

        ROUND(
            DailyCloudCost / IFNULL(Transactions, 0), 4
        ) AS CostPerTransaction,

        ROUND(
            DailyCloudCost / IFNULL(ActiveCustomers, 0), 4
        ) AS CostPerCustomer,

        ROUND(
            DailyCloudCost / IFNULL(ApiCalls, 0), 6
        ) AS CostPerApiCall

    FROM cloud_business_analysis

    ORDER BY Date, ProviderName
""")

#  Display the calculated metrics
print("\nUnit Economics Results:")

result = con.execute("""
    SELECT *
    FROM unit_economics_metrics
    ORDER BY Date, ProviderName
    LIMIT 20
""").df()

print(result)

# Calculate average unit economics
print("\nAverage Unit Economics by Provider:")

summary = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,

        ROUND(AVG(CostPerActiveUser), 4)
            AS AvgCostPerActiveUser,

        ROUND(AVG(CostPerTransaction), 4)
            AS AvgCostPerTransaction,

        ROUND(AVG(CostPerCustomer), 4)
            AS AvgCostPerCustomer,

        ROUND(AVG(CostPerApiCall), 6)
            AS AvgCostPerApiCall

    FROM unit_economics_metrics

    GROUP BY ProviderName, BillingCurrency
    ORDER BY ProviderName
""").df()

print(summary)

#Checking the number of records
count = con.execute("""
    SELECT COUNT(*)
    FROM unit_economics_metrics
""").fetchone()[0]

print("\nTotal Records:", count)






con.close()

print("\nUnit Economics Calculated Successfully!")