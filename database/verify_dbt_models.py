
import duckdb

# Connect to the existing FinOpsFlow database
con = duckdb.connect(
    "C:/Users/Ghansham Belekar/OneDrive/Desktop/FinOpsFlow/database/finopsflow.duckdb",
    read_only=True
)

# Step 1: Check generated dbt tables and views
print("\n--- DBT MODEL VERIFICATION ---")

models = con.execute("""
    SELECT
        table_name,
        table_type
    FROM information_schema.tables
    WHERE table_schema = 'main'
    ORDER BY table_name;
""").fetchdf()

print(models)


# Step 2: Check provider-wise cost
print("\n--- PROVIDER-WISE COST ---")

provider_data = con.execute("""
    SELECT *
    FROM provider_cost;
""").fetchdf()

print(provider_data)


# Step 3: Check monthly cost
print("\n--- MONTHLY COST ---")

monthly_data = con.execute("""
    SELECT *
    FROM monthly_cost;
""").fetchdf()

print(monthly_data)


# Step 4: Check service-wise cost
print("\n--- SERVICE-WISE COST ---")

service_data = con.execute("""
    SELECT *
    FROM service_cost;
""").fetchdf()

print(service_data)


# Close database connection
con.close()

print("\nDBT MODEL VERIFICATION COMPLETED!")
