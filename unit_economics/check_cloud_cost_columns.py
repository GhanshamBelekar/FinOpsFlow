
import duckdb


con = duckdb.connect("database/finopsflow.duckdb")

#  Checking the cloud cost table
print("\nCloud Cost Table Structure:")

columns = con.execute("""
    DESCRIBE stg_cloud_costs
""").df()

print(columns)


print("\nSample Cloud Billing Records:")

data = con.execute("""
    SELECT *
    FROM stg_cloud_costs
    LIMIT 5
""").df()

print(data)

#  Check available date range
print("\nCloud Billing Date Range:")

date_info = con.execute("""
    SELECT
        MIN(ChargePeriodStart) AS FirstDate,
        MAX(ChargePeriodStart) AS LastDate,
        COUNT(*) AS TotalRecords
    FROM stg_cloud_costs
""").df()

print(date_info)


con.close()
