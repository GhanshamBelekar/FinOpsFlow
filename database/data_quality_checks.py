
import duckdb


con = duckdb.connect(
    "C:/Users/Ghansham Belekar/OneDrive/Desktop/FinOpsFlow/database/finopsflow.duckdb",
    read_only=True
)

print("\n Data Quality Checking")


missing_data = con.execute("""
    SELECT
        COUNT(*) AS TotalRecords,

        SUM(CASE WHEN ProviderName IS NULL THEN 1 ELSE 0 END)
            AS MissingProvider,

        SUM(CASE WHEN BillingCurrency IS NULL THEN 1 ELSE 0 END)
            AS MissingCurrency,

        SUM(CASE WHEN ServiceName IS NULL THEN 1 ELSE 0 END)
            AS MissingService,

        SUM(CASE WHEN ChargePeriodStart IS NULL THEN 1 ELSE 0 END)
            AS MissingStartDate,

        SUM(CASE WHEN BilledCost IS NULL THEN 1 ELSE 0 END)
            AS MissingBilledCost,

        SUM(CASE WHEN EffectiveCost IS NULL THEN 1 ELSE 0 END)
            AS MissingEffectiveCost

    FROM stg_cloud_costs
""").fetchdf()

print("\n--- MISSING VALUE CHECK ---")
print(missing_data)




# Check duplicate billing records
duplicate_data = con.execute("""
    SELECT
        ProviderName,
        BillingAccountID,
        ServiceName,
        ServiceCategory,
        BillingCurrency,
        ChargePeriodStart,
        ChargePeriodEnd,
        BilledCost,
        EffectiveCost,

        COUNT(*) AS DuplicateCount

    FROM stg_cloud_costs

    GROUP BY
        ProviderName,
        BillingAccountID,
        ServiceName,
        ServiceCategory,
        BillingCurrency,
        ChargePeriodStart,
        ChargePeriodEnd,
        BilledCost,
        EffectiveCost

    HAVING COUNT(*) > 1
""").fetchdf()

print("\n Duplicate Record Checking ")
print(duplicate_data)

print("Number of duplicate groups:", len(duplicate_data))







# Identify negative cost records
negative_costs = con.execute("""
    SELECT
        ProviderName,
        ServiceName,
        BillingCurrency,
        BilledCost,
        EffectiveCost

    FROM stg_cloud_costs

    WHERE
        BilledCost < 0
        OR EffectiveCost < 0
""").fetchdf()

print("\nNegative Cost Checking")
print(negative_costs)

print("Negative cost records:", len(negative_costs))




# Check incorrect billing date ranges

date_data = con.execute("""
    SELECT
        ProviderName,
        ChargePeriodStart,
        ChargePeriodEnd

    FROM stg_cloud_costs

    WHERE
        CAST(ChargePeriodStart AS TIMESTAMP)
        >
        CAST(ChargePeriodEnd AS TIMESTAMP)

""").fetchdf()

print("\n--- BILLING DATE CHECK ---")
print(date_data)

print("Invalid date records:", len(date_data))





# Recalculate monthly costs from staging data
monthly_validation = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,

        DATE_TRUNC(
            'month',
            CAST(ChargePeriodStart AS TIMESTAMP)
        ) AS BillingMonth,

        SUM(BilledCost) AS RecalculatedMonthlyCost

    FROM stg_cloud_costs

    WHERE ChargePeriodStart IS NOT NULL

    GROUP BY
        ProviderName,
        BillingCurrency,
        BillingMonth

    ORDER BY BillingMonth
""").fetchdf()

print("\n Monthly Cost Validation")
print(monthly_validation)



con.close()

print("\nDATA QUALITY CHECKS COMPLETED!")