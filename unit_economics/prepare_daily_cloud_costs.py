
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")

print("Creating Daily Cloud Costs...")

#  Calculate daily cloud costs
con.execute("""
    CREATE OR REPLACE TABLE daily_cloud_costs AS
    SELECT
        CAST(ChargePeriodStart AS DATE) AS Date,
        ProviderName,
        BillingCurrency,
        SUM(BilledCost) AS DailyCloudCost
    FROM stg_cloud_costs
    WHERE BilledCost IS NOT NULL
    GROUP BY Date, ProviderName, BillingCurrency
    ORDER BY Date
""")

#  Display the daily cloud costs
print("\nDaily Cloud Costs:")

result = con.execute("""
    SELECT * FROM daily_cloud_costs
    ORDER BY Date
""").df()

print(result)

# Count total records
count = con.execute("""
    SELECT COUNT(*) FROM daily_cloud_costs
""").fetchone()[0]

print("\nTotal Records:", count)

#  total cost by provider
print("\nCloud Cost by Provider:")

summary = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,
        SUM(DailyCloudCost) AS TotalCost
    FROM daily_cloud_costs
    GROUP BY ProviderName, BillingCurrency
""").df()

print(summary)

print("\nChecking Missing Values:")

missing = con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE Date IS NULL) AS MissingDates,
        COUNT(*) FILTER (WHERE ProviderName IS NULL) AS MissingProviders,
        COUNT(*) FILTER (WHERE BillingCurrency IS NULL) AS MissingCurrencies,
        COUNT(*) FILTER (WHERE DailyCloudCost IS NULL) AS MissingCosts
    FROM daily_cloud_costs
""").df()

print(missing)





con.close()

print("\nDaily Cloud Costs Created Successfully!")
