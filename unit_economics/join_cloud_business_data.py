
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")



#Check whether both tables contain data
print("Checking source tables...")

cloud_count = con.execute("""
    SELECT COUNT(*) FROM daily_cloud_costs
""").fetchone()[0]

business_count = con.execute("""
    SELECT COUNT(*) FROM daily_business_metrics
""").fetchone()[0]

print("Daily Cloud Cost Records:", cloud_count)
print("Business Activity Records:", business_count)

#Join cloud costs with business activity
# We use Date because both tables contain daily records.

con.execute("""
    CREATE OR REPLACE TABLE cloud_business_analysis AS

    SELECT
        c.Date,
        c.ProviderName,
        c.BillingCurrency,
        c.DailyCloudCost,
        b.ActiveUsers,
        b.Transactions,
        b.ActiveCustomers,
        b.ApiCalls

    FROM daily_cloud_costs AS c

    INNER JOIN daily_business_metrics AS b
        ON c.Date = b.Date

    ORDER BY
        c.Date,
        c.ProviderName
""")

# Display the joined data
print("\nJoined Cloud Cost and Business Activity Data:")

result = con.execute("""
    SELECT *
    FROM cloud_business_analysis
    ORDER BY Date, ProviderName
    LIMIT 20
""").df()

print(result)

# Check total joined records
joined_count = con.execute("""
    SELECT COUNT(*)
    FROM cloud_business_analysis
""").fetchone()[0]

print("\nTotal Joined Records:", joined_count)

#  Check data by provider and currency
print("\nProvider-wise Joined Records:")

summary = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,
        COUNT(*) AS TotalRecords,
        MIN(Date) AS FirstDate,
        MAX(Date) AS LastDate
    FROM cloud_business_analysis
    GROUP BY ProviderName, BillingCurrency
    ORDER BY ProviderName
""").df()

print(summary)

# Check for missing business activity values
print("\nChecking Missing Business Values:")

missing = con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE ActiveUsers IS NULL) AS MissingUsers,
        COUNT(*) FILTER (WHERE Transactions IS NULL) AS MissingTransactions,
        COUNT(*) FILTER (WHERE ActiveCustomers IS NULL) AS MissingCustomers,
        COUNT(*) FILTER (WHERE ApiCalls IS NULL) AS MissingApiCalls
    FROM cloud_business_analysis
""").df()

print(missing)






con.close()

print("\nCloud and Business Data Joined Successfully!")