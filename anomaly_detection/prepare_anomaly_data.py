
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")

print("Preparing data for anomaly detection...")

# Prepare daily cloud cost data
con.execute("""
    CREATE OR REPLACE TABLE daily_anomaly_costs AS

    SELECT
        CAST(ChargePeriodStart AS DATE) AS Date,
        ProviderName,
        ServiceName AS CostTarget,
        ServiceName,
        BillingCurrency,
        SUM(BilledCost) AS DailyCost

    FROM stg_cloud_costs

    WHERE BilledCost IS NOT NULL

    GROUP BY
        Date,
        ProviderName,
        ServiceName,
        BillingCurrency

    ORDER BY Date
""")

#  Display the prepared data
result = con.execute("""
    SELECT *
    FROM daily_anomaly_costs
    ORDER BY Date
    LIMIT 20
""").df()

print("\nPrepared Daily Cost Data:")
print(result)



all_data = con.execute("""
    SELECT *
    FROM daily_anomaly_costs
""").df()

all_data.to_csv(
    "datasets/power_BI_data/daily_anomaly_costs.csv",
    index=False
)

print("\nTotal Records:", len(all_data))






con.close()

print("\nData prepared successfully!")
