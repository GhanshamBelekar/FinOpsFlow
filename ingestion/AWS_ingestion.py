
import pandas as pd


# Function to load billing data
def load_data(file_path):

    df = pd.read_csv(file_path)

    if df.empty:
        print("Warning: Dataset is empty.")
        return None

    print("Billing data loaded successfully.")

    return df


# Function to inspect billing data
def inspect_data(df):

    if df is None:
        return

    print("\n========== DATASET INSPECTION ==========")

    # Dataset dimensions
    print("\nDataset Shape:", df.shape)

    # First five records
    print("\nFirst Five Records:")
    print(df.head())

    # Column information
    print("\nColumn Information:")
    df.info()

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nTotal Missing Values:", df.isnull().sum().sum())

    # Missing value percentage
    print("\nMissing Value Percentage:")
    print((df.isnull().mean() * 100).round(2))

    # Duplicate records
    print("\nDuplicate Records:", df.duplicated().sum())

    # Column names
    print("\nDataset Columns:")
    print(df.columns.tolist())

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Numerical data summary
    print("\nNumerical Data Summary:")
    print(df.describe())

    # Categorical data summary
    print("\nCategorical Data Summary:")
    print(df.describe(include='object'))

    # Unique values
    print("\nUnique Values:")
    print(df.nunique())

    
    
     # AWS service-wise cost analysis

    cost = df.groupby('lineItem/ProductCode')['lineItem/UnblendedCost'].sum()

    print("Total cost:  $",df["lineItem/UnblendedCost"].sum())

    for service, amount in cost.sort_values(ascending=False).items():
        print(service, ":","$", round(amount, 2), 
          "(", round(amount/cost.sum()*100, 2), "%)")


# Main function
def main():

    file_path = "datasets/raw_datasets/aws_billing.csv"

    df = load_data(file_path)

    inspect_data(df)


# Execute main function
if __name__ == "__main__":
    main()
