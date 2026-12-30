
import duckdb

con = duckdb.connect("database/finopsflow.duckdb")




print("Starting Cloud Cost Allocation...")

#  Create allocation rules
con.execute("""
    CREATE OR REPLACE TABLE allocation_rules AS
    SELECT *
    FROM (
        VALUES
        ('AWS', 'AmazonEC2', 'Development', 0.60),
        ('AWS', 'AmazonEC2', 'Production', 0.40),
        ('AWS', 'AmazonS3', 'Data Analytics', 1.00),
        ('AWS', 'AmazonCloudWatch', 'DevOps', 1.00),
        ('AWS', 'AmazonRDS', 'Development', 0.50),
        ('AWS', 'AmazonRDS', 'Production', 0.50),
        ('AWS', 'AmazonVPC', 'DevOps', 1.00),

        ('Azure', 'Dv5/DSv5 Series', 'Production', 1.00),
        ('Azure', 'Analytics Logs', 'Data Analytics', 1.00),
        ('Azure', 'General Block Blob v2', 'Data Analytics', 1.00),
        ('Azure', 'Fsv2 Series', 'Production', 1.00),
        ('Azure', 'Rtn Preference: MGN', 'Migration', 1.00),
        ('Azure', 'Premium v3 Plan', 'Production', 1.00),
        ('Azure', 'Premium SSD Managed Disks', 'Production', 1.00),
        ('Azure', 'General Purpose - Compute Gen5', 'Production', 1.00),
        ('Azure', 'NAT Gateway', 'Networking', 1.00),
        ('Azure', 'Standard HDD Managed Disks', 'Production', 1.00),
        ('Azure', 'Bsv2 Series', 'Production', 1.00),
        ('Azure', 'IP Addresses', 'Networking', 1.00),
        ('Azure', 'Esv5 Series', 'Production', 1.00)

    ) AS rules(
        ProviderName,
        ServiceName,
        Department,
        AllocationPercentage
    )
""")

print("\nAllocation Rules Created!")

#  Check allocation percentages
print("\nChecking Allocation Rules:")

rules = con.execute("""
    SELECT
        ProviderName,
        ServiceName,
        SUM(AllocationPercentage) AS TotalPercentage
    FROM allocation_rules
    GROUP BY ProviderName, ServiceName
    ORDER BY ProviderName, ServiceName
""").df()

print(rules)

#Calculate daily service costs
con.execute("""
    CREATE OR REPLACE TABLE service_daily_costs AS
    SELECT
        CAST(ChargePeriodStart AS DATE) AS Date,
        ProviderName,
        ServiceName,
        BillingCurrency,
        SUM(BilledCost) AS ServiceCost
    FROM stg_cloud_costs
    WHERE BilledCost IS NOT NULL
    GROUP BY Date, ProviderName, ServiceName, BillingCurrency
""")

print("\nDaily Service Costs Created!")

#Allocate costs to departments
con.execute("""
    CREATE OR REPLACE TABLE allocated_cloud_costs AS
    SELECT
        c.Date,
        c.ProviderName,
        c.ServiceName,
        r.Department,
        c.BillingCurrency,
        c.ServiceCost,
        r.AllocationPercentage,
        ROUND(c.ServiceCost * r.AllocationPercentage, 2) AS AllocatedCost
    FROM service_daily_costs c
    LEFT JOIN allocation_rules r
        ON c.ProviderName = r.ProviderName
        AND c.ServiceName = r.ServiceName
""")

# Display allocated costs
print("\nAllocated Cloud Costs:")

result = con.execute("""
    SELECT *
    FROM allocated_cloud_costs
    ORDER BY Date
    LIMIT 20
""").df()

print(result)

# Calculate department-wise costs
print("\nDepartment-wise Cloud Costs:")

summary = con.execute("""
    SELECT
        ProviderName,
        Department,
        BillingCurrency,
        ROUND(SUM(AllocatedCost), 2) AS TotalCost
    FROM allocated_cloud_costs
    WHERE Department IS NOT NULL
    GROUP BY ProviderName, Department, BillingCurrency
    ORDER BY ProviderName, Department
""").df()

print(summary)

# services without allocation rules
print("\nServices Without Allocation Rules:")

unallocated = con.execute("""
    SELECT DISTINCT
        ProviderName,
        ServiceName,
        BillingCurrency
    FROM allocated_cloud_costs
    WHERE Department IS NULL
""").df()

print(unallocated)



con.close()

print("\nCloud Cost Allocation Completed Successfully!")
