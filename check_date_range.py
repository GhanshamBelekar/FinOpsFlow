# This step is important in your FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  because we need to make sure that your billing data and business activity data cover the same dates.

import duckdb

# Connect to existing DuckDB database
con = duckdb.connect(
    "database/finopsflow.duckdb"
)

# Check billing date range
query = """
SELECT
    MIN(CAST(ChargePeriodStart AS DATE)) AS Start_Date,
    MAX(CAST(ChargePeriodStart AS DATE)) AS End_Date,
    COUNT(*) AS Total_Records
FROM stg_cloud_costs;
"""

result = con.execute(query).fetchdf()

print(result)

con.close()