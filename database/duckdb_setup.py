import duckdb
con = duckdb.connect("finopsflow.duckdb")

# AWS Parquet file path
aws_path = "datasets/processed/aws_billing.parquet"
con.execute(f"""
    CREATE OR REPLACE VIEW aws_billing AS
    SELECT * FROM read_parquet('{aws_path}')
""")

print("AWS billing view created!")




# azure Parquet file path
azure_path = "datasets/processed/azure_billing.parquet"
con.execute(f"""
    CREATE OR REPLACE VIEW azure_billing AS
    SELECT * FROM read_parquet('{azure_path}')
""")

print("AZURE billing view created!")



# Total AWS record
aws_count = con.execute("""
    SELECT COUNT(*)
    FROM aws_billing
""").fetchone()[0]

print("\nTotal AWS Records:", aws_count)



# Total AZURE record
azure_count = con.execute("""
    SELECT COUNT(*)
    FROM azure_billing
""").fetchone()[0]

print("\nTotal AZURE Records:", azure_count)










# AWS records
print("\nAWS Data:")

print(
    con.execute("""
        SELECT *
        FROM aws_billing
        LIMIT 5
    """).df()
)

# Azure records
print("\nAzure Data:")

print(
    con.execute("""
        SELECT *
        FROM azure_billing
        LIMIT 5
    """).df()
)





# Open the SQL file
with open("database/aws_queries.sql", "r") as file:

    # Read all SQL queries
    queries = file.read()

# Separate the queries
query_list = queries.split(";")

# Execute each query one by one
for i, query in enumerate(query_list, start=1):

    if query.strip():

        print("\nQuery Number:", i)

        # Run the SQL query
        result = con.execute(query)

        # Display the result
        print(result.df())

print("\nAll SQL queries executed successfully!")