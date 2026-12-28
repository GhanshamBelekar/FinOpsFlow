
import pandas as pd
import os

# Create sample business activity data

data = {
    "Date": [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-04",
        "2026-12-05",
        "2026-12-06",
        "2026-12-07",
        "2026-12-08",
        "2026-12-09",
        "2026-12-10"
    ],

    "ActiveUsers": [
        1000, 1200, 1500, 1300, 1600,
        1800, 1700, 2000, 2200, 2500
    ],

    "Transactions": [
        3000, 3500, 4000, 3800, 4500,
        5000, 4800, 5500, 6000, 6500
    ],

    "ActiveCustomers": [
        800, 950, 1100, 1000, 1200,
        1350, 1300, 1500, 1650, 1800
    ],

    "ApiCalls": [
        10000, 12000, 15000, 14000, 17000,
        19000, 18500, 22000, 24000, 27000
    ]
}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])



# Save the dataset
df.to_csv(
    "datasets/business_data/daily_business_metrics.csv",
    index=False
)

print("Business activity dataset created successfully!")

# Display dataset
print(df)

# Display basic information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate dates
print("\nDuplicate Dates:")
print(df["Date"].duplicated().sum())

print("\nTotal Records:", len(df))