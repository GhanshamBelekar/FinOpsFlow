
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os


# Partition 1: Convert CSV into Parquet
def convert_to_parquet(input_file, output_file):

    # Load cleaned CSV dataset
    df = pd.read_csv(input_file)

    # Convert DataFrame into Arrow Table
    table = pa.Table.from_pandas(
        df,
        preserve_index=False
    )

    # Save as Parquet with Snappy compression
    pq.write_table(
        table,
        output_file,
        compression="snappy"
    )

    print("Parquet file created successfully:", output_file)


# Partition 2: Verify Parquet files
def verify_parquet(csv_file, parquet_file, dataset_name):

    # Read CSV and Parquet files
    csv_df = pd.read_csv(csv_file)
    parquet_df = pd.read_parquet(parquet_file)

    print("\n==========", dataset_name, "VERIFICATION ==========")

    # Check row counts
    print("CSV Row Count:", len(csv_df))
    print("Parquet Row Count:", len(parquet_df))

    # Compare row counts
    if len(csv_df) == len(parquet_df):
        print("Row Count Verification: PASSED")
    else:
        print("Row Count Verification: FAILED")

    # Check columns
    print("\nCSV Columns:", len(csv_df.columns))
    print("Parquet Columns:", len(parquet_df.columns))

    # Check readability
    print("\nParquet file read successfully.")

    # Display first five records
    print("\nFirst Five Records:")
    print(parquet_df.head())


# Partition 3: Main function
def main():

  

    # AWS file paths
    aws_csv = "../datasets/processed/aws_billing_cleaned.csv"
    aws_parquet = "../datasets/processed/aws_billing.parquet"

    # Azure file paths
    azure_csv = "../datasets/processed/azure_billing_cleaned.csv"
    azure_parquet = "../datasets/processed/azure_billing.parquet"

    # Convert AWS dataset
    convert_to_parquet(aws_csv, aws_parquet)

    # Convert Azure dataset
    convert_to_parquet(azure_csv, azure_parquet)

    # Verify AWS Parquet file
    verify_parquet(
        aws_csv,
        aws_parquet,
        "AWS"
    )

    # Verify Azure Parquet file
    verify_parquet(
        azure_csv,
        azure_parquet,
        "AZURE"
    )

    print("\n========== PARQUET CONVERSION COMPLETED ==========")


# Execute main function
if __name__ == "__main__":
    main()
