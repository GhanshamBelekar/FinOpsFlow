
import pandas as pd
import duckdb

# Step 1: Read the business activity CSV file
df = pd.read_csv("datasets/business_data/daily_business_metrics.csv")

# Step 2: Convert Date column into date format
df["Date"] = pd.to_datetime(df["Date"])

# Step 3: Connect to the existing DuckDB database
con = duckdb.connect("database/finopsflow.duckdb")

# Step 4: Register the Pandas DataFrame in DuckDB
con.register("business_data", df)

# Step 5: Create a table in DuckDB
con.execute("""
    CREATE OR REPLACE TABLE daily_business_metrics AS
    SELECT *
    FROM business_data
""")

# Step 6: Display the table data
print("\nDaily Business Metrics Table:")
result = con.execute("""
    SELECT *
    FROM daily_business_metrics
    ORDER BY Date
""").df()

print(result)

# Step 7: Check the total number of records
count = con.execute("""
    SELECT COUNT(*)
    FROM daily_business_metrics
""").fetchone()[0]

print("\nTotal Records Loaded:", count)

# Step 8: Check the table structure
print("\nTable Structure:")
print(con.execute("""
    DESCRIBE daily_business_metrics
""").df())

# Step 9: Close the database connection
con.close()

print("\nBusiness data loaded into DuckDB successfully!")
