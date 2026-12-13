## AWS Billing Dataset – Data Cleaning Summary
1. Dataset Loading: Loaded the raw AWS billing dataset using Pandas.
2. Missing Value Inspection: Identified missing values in all columns using isnull().sum().
3. For the columns UsageType,Operation,ResourceId, Pricing Term,Product Region,Resource Name,Environment :Replaced missing values   with Not Applicable for Tax records and Untagged for Usage records.
4. Date Conversion: Converted UsageStartDate into datetime format.
5. Account ID Conversion: Converted UsageAccountId into Pandas string format.
6. There were no any duplicate records present.
7. Data Validation: Checked remaining missing values, invalid dates, negative costs, and currency distribution.
8. Save Cleaned Dataset: Saved the cleaned AWS dataset as aws_billing_cleaned.csv in the processed folder.
Output File: datasets/processed/aws_billing_cleaned.csv






## Azure Billing Dataset – Data Cleaning Summary
1. Dataset Loading: Loaded the raw Azure billing dataset using Pandas.
2. Missing Value Inspection: Identified missing values in all columns using isnull().sum().
3. Tags: Replaced missing values in the Tags column with Untagged.
4. Date Conversion: Converted the Date column into datetime format.
5. There were no any duplicate records present.8. Data Validation: Checked remaining missing values, invalid dates, data types, and duplicate records.
6. Save Cleaned Dataset: Saved the cleaned Azure dataset as azure_billing_cleaned.csv in the processed folder.
Output File: datasets/processed/azure_billing_cleaned.csv