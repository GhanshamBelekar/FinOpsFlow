
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")

print("Business Analysis...")

#  Daily cloud spending trends
print("\n1. Daily Cloud Spending Trends:")

daily_costs = con.execute("""
    SELECT
        Date,
        ProviderName,
        BillingCurrency,
        ROUND(DailyCloudCost, 2) AS DailyCloudCost
    FROM daily_cloud_costs
    ORDER BY Date, ProviderName
""").df()

print(daily_costs)

#Total cloud spending by provider
print("\n2. Total Cloud Spending by Provider:")

provider_costs = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,
        ROUND(SUM(DailyCloudCost), 2) AS TotalCloudCost
    FROM daily_cloud_costs
    GROUP BY ProviderName, BillingCurrency
    ORDER BY ProviderName
""").df()

print(provider_costs)

# Average cost per active user
print("\n3. Average Cost per Active User:")

user_cost = con.execute("""
    SELECT
        ProviderName,
        BillingCurrency,
        ROUND(AVG(CostPerActiveUser), 4)
            AS AverageCostPerUser
    FROM unit_economics_metrics
    GROUP BY ProviderName, BillingCurrency
    ORDER BY ProviderName
""").df()

print(user_cost)

# Cloud cost and transaction activity
print("\n4. Cloud Cost and Transaction Activity:")

transaction_analysis = con.execute("""
    SELECT
        Date,
        ProviderName,
        BillingCurrency,
        DailyCloudCost,
        Transactions,
        ROUND(
            DailyCloudCost / NULLIF(Transactions, 0), 4
        ) AS CostPerTransaction
    FROM cloud_business_analysis
    ORDER BY Date, ProviderName
""").df()

print(transaction_analysis)

#  Department-wise allocated cloud spending
print("\n5. Department-wise Cloud Spending:")

department_costs = con.execute("""
    SELECT
        ProviderName,
        Department,
        BillingCurrency,
        ROUND(SUM(AllocatedCost), 2) AS TotalAllocatedCost
    FROM allocated_cloud_costs
    WHERE Department IS NOT NULL
    GROUP BY
        ProviderName,
        Department,
        BillingCurrency
    ORDER BY ProviderName, Department
""").df()

print(department_costs)



# Export analysis results for Power BI

daily_costs.to_csv(
    "datasets/processed/daily_cloud_costs_analysis.csv",
    index=False
)

provider_costs.to_csv(
    "datasets/processed/provider_cost_analysis.csv",
    index=False
)

user_cost.to_csv(
    "datasets/processed/cost_per_user_analysis.csv",
    index=False
)

transaction_analysis.to_csv(
    "datasets/processed/transaction_cost_analysis.csv",
    index=False
)

department_costs.to_csv(
    "datasets/processed/department_cost_analysis.csv",
    index=False
)

print("\nAnalysis CSV files exported successfully!")




con.close()

print("\nBusiness Analysis Completed Successfully!")