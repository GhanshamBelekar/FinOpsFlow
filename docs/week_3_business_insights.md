# FINOPSFLOW
## Week 3 – Unit Economics and Cost Allocation
 

---

##  Introduction

The main objective of Week 3 was to connect cloud billing information with business activity metrics to understand the relationship between cloud spending and business operations.

AWS and Azure billing data were analysed along with daily business activity metrics. The prepared datasets were stored and processed using DuckDB.

This analysis helps understand cloud spending patterns, calculate unit economics and demonstrate how cloud expenses can be distributed across different departments.

##   Objectives

The main objectives of Week 3 were:

- Prepare a daily business activity dataset.
- Load business activity data into DuckDB.
- Calculate daily cloud spending from AWS and Azure billing records.
- Join cloud billing data with business activity data.
- Calculate important unit economics metrics.
- Demonstrate cloud cost allocation across departments.
- Analyse cloud spending and prepare business insights.

##   Business Activity Dataset

A sample daily business activity dataset was created using Python and Pandas.

The dataset contains the following columns:

| Column | Description |
|---|---|
| Date | Date of business activity |
| ActiveUsers | Number of active users |
| Transactions | Number of transactions |
| ActiveCustomers | Number of active customers |
| ApiCalls | Number of API calls |

The dataset contains 10 days of sample business activity from September 1 to September 10, 2026.

 Note:  The business activity values are simulated for educational and analytical purposes. They do not represent actual application or customer usage.

##   Daily Cloud Cost Preparation

AWS and Azure billing records were processed using DuckDB.

Daily cloud costs were calculated by grouping billing records based on:

- Billing date
- Cloud provider
- Billing currency

The `BilledCost` column was used to calculate daily cloud spending because the `EffectiveCost` field was unavailable in the current dataset.

AWS costs were maintained in USD, while Azure costs were maintained in INR. Both currencies were analysed separately.

A new table named `daily_cloud_costs` was created.

##  Joining Cloud Costs with Business Activity

The daily cloud cost table was joined with the daily business activity table using the common `Date` column.

An SQL INNER JOIN was used to combine the matching records.

The resulting table, `cloud_business_analysis`, contains:

- Date
- ProviderName
- BillingCurrency
- DailyCloudCost
- ActiveUsers
- Transactions
- ActiveCustomers
- ApiCalls

The matching period covers September 1–10, 2026.

This combined dataset provides the basis for analysing cloud spending in relation to business activity.

##  Unit Economics Calculation

Unit economics metrics were calculated to understand the cloud cost associated with different business activities.

The following formulas were used:

# Cost per Active User 

Cost per Active User = Daily Cloud Cost / Active Users

# Cost per Transaction 

Cost per Transaction = Daily Cloud Cost / Transactions

# Cost per Customer 

Cost per Customer = Daily Cloud Cost / Active Customers

# Cost per API Call 

Cost per API Call = Daily Cloud Cost / API Calls

These metrics were calculated separately for AWS and Azure.

A new table named `unit_economics_metrics` was created to store the calculated results.

##  Cloud Cost Allocation

Cloud cost allocation was implemented to demonstrate how cloud service expenses can be distributed across different departments.

Allocation rules were created for the AWS and Azure services available in the billing dataset.

The sample departments included:

- Development
- Production
- DevOps
- Data Analytics
- Migration
- Networking

For example, AmazonEC2 costs were divided between Development and Production using sample allocation percentages.

The allocation formula was:

# Allocated Cost = Service Cost × Allocation Percentage 

The following DuckDB tables were created:

| Table                        | Purpose                                  |
|------------------------------|------------------------------------------|
| allocation_rules             | Stores allocation percentages            |
| service_daily_costs          | Stores daily service-wise costs          |
| allocated_cloud_costs        | Stores department-wise allocated costs   |

The allocation percentages were illustrative assumptions and were not derived from actual departmental usage.

##  Business Analysis

The prepared datasets were analysed to understand cloud spending and business activity.

The following analyses were performed:

# Daily Cloud Spending Analysis 

Daily cloud spending was organised by date and cloud provider to understand spending patterns over time.

# Provider-wise Cost Analysis 

AWS and Azure costs were analysed separately to understand the spending associated with each provider.

#  Cost per Active User Analysis 

The average cost per active user was calculated to understand the cloud spending associated with daily active users.

# Transaction Cost Analysis 

Cost per transaction was calculated to understand the cloud cost associated with transaction activity.

# Department-wise Cost Analysis 

Allocated cloud expenses were grouped by department to understand how costs were distributed under the sample allocation rules.

## Business Insights

The Week 3 analysis provides the following insights:

1. Daily cloud cost monitoring helps track changes in cloud spending.
2. Provider-wise analysis helps understand the spending patterns of AWS and Azure.
3. Unit economics metrics help relate cloud expenses to business activity.
4. Service-level cost allocation provides visibility into department-wise cloud expenses.
5. Monitoring cost per transaction and cost per active user can help identify potential cost optimisation opportunities.
6. Regular analysis of cloud spending can support better cloud budget planning.

These are general observations from the analysis approach. Specific numerical findings should be added using the actual generated reports.

## Limitations

The following limitations were identified:

- Business activity data was simulated rather than collected from a real application.
- Department allocation percentages were sample assumptions.
- AWS and Azure billing costs were maintained in separate currencies.
- Cost-per-user and cost-per-transaction figures are provider-level ratios, not direct measurements of resource consumption by individual users or transactions.
- The analysis used the available billing data and the matching business activity period.
- EffectiveCost was unavailable in the current dataset, so BilledCost was used.



#  Week 3 Deliverables

The following deliverables were prepared:

- Daily business activity dataset.
- Business activity data loaded into DuckDB.
- Daily cloud cost table.
- Combined cloud and business activity table.
- Unit economics metrics table.
- Cloud cost allocation rules.
- Department-wise allocated cloud cost table.
- Business analysis CSV reports.
- Week 3 business insights report.

