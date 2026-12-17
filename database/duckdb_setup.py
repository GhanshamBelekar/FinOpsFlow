import duckdb
con = duckdb.connect("finopsflow.duckdb")


# con.execute("DROP VIEW IF EXISTS aws_billing")
# con.execute("DROP VIEW IF EXISTS azure_billing")
# con.execute("DROP VIEW IF EXISTS cloud_cost")
# print("Old billing views removed!")


# AWS Parquet file path
aws_path = "datasets/processed/aws_focus.parquet"
con.execute(f"""
    CREATE OR REPLACE TABLE aws_billing AS
    SELECT * FROM read_parquet('{aws_path}')
""")

print("AWS billing table created!")




# azure Parquet file path
azure_path = "datasets/processed/azure_focus.parquet"
con.execute(f"""
    CREATE OR REPLACE TABLE azure_billing AS
    SELECT * FROM read_parquet('{azure_path}')
""")

print("AZURE billing table created!")


cloud_path ="datasets/processed/cloud_costs_focus.parquet"
con.execute(f"""
    CREATE OR REPLACE TABLE cloud_cost AS
    SELECT * FROM read_parquet('{cloud_path}') 
""")
print("Combined cloud billing table created!")





for table in ["aws_billing", "azure_billing", "cloud_cost"]:
    count = con.execute(f"SELECT COUNT(*) FROM {table}")


    print(table,":",count)






# AWS records
print("\nAWS Data:")

print(
    con.execute("""
        SELECT * FROM aws_billing
        LIMIT 5
    """).df()
)

# Azure records
print("\nAzure Data:")

print(
    con.execute("""
        SELECT *FROM azure_billing 
        LIMIT 5
    """).df()
)

# combined records
print("Combined Data:")
print(con.execute("""SELECT * FROM cloud_cost
                    LIMIT 5 """).df())
print(con.execute(""" SELECT * FROM cloud_cost WHERE ProviderName = 'Azure' LIMIT 5 """).df())



# Open the SQL file
# with open("database/aws_queries.sql", "r") as file:

#     # Read all SQL queries
#     queries = file.read()

# # Separate the queries
# query_list = queries.split(";")






# # Execute each query one by one
# for i, query in enumerate(query_list, start=1):

#     if query.strip():

#         print("\nQuery Number:", i)

#         # Run the SQL query
#         result = con.execute(query)

#         # Display the result
#         print(result.df())

# print("\nAll SQL queries executed successfully!")




# Service provider distribution
print(con.execute("""SELECT 
                ProviderName,
                BillingCurrency,
                COUNT(*) AS Total_Records,
                sum(BilledCost) AS Total_Cost
                FROM cloud_cost GROUP BY ProviderName ,BillingCurrency""").df())










con.close()
print("\n Duckdb setup completed")