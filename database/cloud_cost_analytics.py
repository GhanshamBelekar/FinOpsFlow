import duckdb
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "database" / "finopsflow.duckdb"

OUTPUT_DIR = BASE_DIR / "datasets" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)




con = duckdb.connect(DATABASE_PATH)

print("Connected to DuckDB successfully!")



queries = {


    "Column_Names":""" SELECT * FROM cloud_cost limit 5""",

    

    # Query 1: Provider-wise cloud cost
    "provider_wise_cost": """
        SELECT
            ProviderName,
            BillingCurrency,
            SUM(BilledCost) AS TotalCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            BillingCurrency
        ORDER BY TotalCost DESC
    """,

    # Query 2: Monthly cloud cost
    "monthly_cloud_cost": """
        SELECT
            ProviderName,
            BillingCurrency,
            DATE_TRUNC('month', ChargePeriodStart) AS BillingMonth,
            SUM(BilledCost) AS MonthlyCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            BillingCurrency,
            BillingMonth
        ORDER BY BillingMonth
    """,

    # Query 3: Service-wise spending
    "service_wise_cost": """
        SELECT
            ProviderName,
            ServiceName,
            ServiceCategory,
            BillingCurrency,
            SUM(BilledCost) AS TotalCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            ServiceName,
            ServiceCategory,
            BillingCurrency
        ORDER BY TotalCost DESC
    """,

    # Query 4: Top 10 expensive services
    "top_10_services": """
        SELECT
            ProviderName,
            ServiceName,
            ServiceCategory,
            BillingCurrency,
            SUM(BilledCost) AS TotalCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            ServiceName,
            ServiceCategory,
            BillingCurrency
        ORDER BY TotalCost DESC
        LIMIT 10
    """,

    # Query 5: Account-wise cloud cost
    "account_wise_cost": """
        SELECT
            ProviderName,
            BillingAccountID,
            BillingAccountName,
            BillingCurrency,
            SUM(BilledCost) AS AccountCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            BillingAccountID,
            BillingAccountName,
            BillingCurrency
        ORDER BY AccountCost DESC
    """,

    # Query 6: Billed cost vs effective cost
    "cost_comparison": """
        SELECT
            ProviderName,
            ServiceName,
            BillingCurrency,
            SUM(BilledCost) AS TotalBilledCost,
            SUM(EffectiveCost) AS TotalEffectiveCost
        FROM cloud_cost
        GROUP BY
            ProviderName,
            ServiceName,
            BillingCurrency
        ORDER BY TotalBilledCost DESC
    """,

    # Query 7: Billing data quality analysis
    "data_quality_report": """
        SELECT
            ProviderName,
            COUNT(*) AS TotalRecords,

            SUM(CASE
                WHEN BilledCost IS NULL THEN 1
                ELSE 0
            END) AS MissingCost,

            SUM(CASE
                WHEN ServiceName IS NULL THEN 1
                ELSE 0
            END) AS MissingService,

            SUM(CASE
                WHEN ChargePeriodStart IS NULL THEN 1
                ELSE 0
            END) AS MissingDate,

            SUM(CASE
                WHEN BillingCurrency IS NULL THEN 1
                ELSE 0
            END) AS MissingCurrency

        FROM cloud_cost
        GROUP BY ProviderName
    """
}



for query_name, sql_query in queries.items():

    print("\n==========", query_name, "==========")

    result = con.execute(sql_query).df()

    print(result)


    # Save result as CSV
    output_file = OUTPUT_DIR / f"{query_name}.csv"

    result.to_csv(output_file, index=False)

    print("Saved:", output_file.name)