
import duckdb

# Connect to the existing FinOpsFlow database
con = duckdb.connect(
    "C:/Users/Ghansham Belekar/OneDrive/Desktop/FinOpsFlow/database/finopsflow.duckdb",
    read_only=True
)

# Export standardized billing data into Parquet
con.execute("""
    COPY (
        SELECT
            ProviderName,
            BillingAccountID,
            ServiceName,
            ServiceCategory,
            BillingCurrency,
            ChargePeriodStart,
            ChargePeriodEnd,
            BilledCost,
            EffectiveCost
        FROM stg_cloud_costs
    )
    TO 'datasets/processed/cloud_costs.parquet'
    (FORMAT PARQUET, COMPRESSION SNAPPY)
""")

print("Cloud billing data exported successfully!")

con.close()