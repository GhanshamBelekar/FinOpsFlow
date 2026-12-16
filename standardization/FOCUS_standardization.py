
import pandas as pd





def load_aws_data():

    file_path = "datasets/processed/aws_billing.parquet"


    aws = pd.read_parquet(file_path)

    print("\nAWS billing data loaded successfully!")
    

    return aws




def load_azure_data():

    file_path = "datasets/processed/azure_billing.parquet"

  

    azure = pd.read_parquet(file_path)

    print("\nAzure billing data loaded successfully!")
    

    return azure


# Standardization

def standardize_aws_data(aws):

    print("\nAWS STANDARDIZATION:")

    focus =pd.DataFrame(index=aws.index)

    focus["ProviderName"] = "AWS"

    focus["BillingAccountID"] = aws["lineItem/UsageAccountId"]

    focus["ServiceName"] = aws["lineItem/ProductCode"]

    if "product/ProductFamily" in aws.columns:
        focus["ServiceCategory"] = aws["product/ProductFamily"]
    else:
        focus["ServiceCategory"] = pd.NA

    focus["BillingCurrency"] = aws["lineItem/CurrencyCode"]

    focus["ChargePeriodStart"] = pd.to_datetime(
        aws["lineItem/UsageStartDate"],
        errors="coerce",
        utc=True
    )

    
    if "lineItem/UsageEndDate" in aws.columns:
        focus["ChargePeriodEnd"] = pd.to_datetime(
            aws["lineItem/UsageEndDate"],
            errors="coerce",
            utc=True
        )
    else:
        focus["ChargePeriodEnd"] = pd.NaT

    
    focus["BilledCost"] = pd.to_numeric(
        aws["lineItem/UnblendedCost"],
        errors="coerce"
    )

   
    if "lineItem/NetUnblendedCost" in aws.columns:
        focus["EffectiveCost"] = pd.to_numeric(
            aws["lineItem/NetUnblendedCost"],
            errors="coerce"
        )
    else:
        focus["EffectiveCost"] = pd.NA

    print("AWS standardization completed!")





    return focus


# =====================================================
# 4. STANDARDIZE AZURE DATA
# =====================================================

def standardize_azure_data(azure):

    print("\n========== AZURE STANDARDIZATION ==========")

    focus = pd.DataFrame(index=azure.index)

    # Provider name
    focus["ProviderName"] = "Azure"

    # Billing account ID
    # SubscriptionName is not a subscription ID.
    focus["BillingAccountId"] = pd.NA

    # Preserve subscription name separately
    if "SubscriptionName" in azure.columns:
        focus["BillingAccountName"] = azure["SubscriptionName"]
    else:
        focus["BillingAccountName"] = pd.NA

    # Service name
    if "MeterSubCategory" in azure.columns:
        focus["ServiceName"] = azure["MeterSubCategory"]
    else:
        focus["ServiceName"] = azure["MeterCategory"]

    # Service category
    focus["ServiceCategory"] = azure["MeterCategory"]

    # Billing currency
    focus["BillingCurrency"] = azure["BillingCurrency"]

    # Charge period start
    focus["ChargePeriodStart"] = pd.to_datetime(
        azure["Date"],
        errors="coerce",
        utc=True
    )

    # Charge period end
    # Not available in the current source columns
    focus["ChargePeriodEnd"] = pd.NaT

    # Billed cost
    focus["BilledCost"] = pd.to_numeric(
        azure["CostInBillingCurrency"],
        errors="coerce"
    )

    # Effective cost
    # Not separately available in the current source columns
    focus["EffectiveCost"] = pd.NA

    print("Azure standardization completed!")

    return focus


# =====================================================
# 5. VALIDATE FOCUS DATA
# =====================================================

def validate_focus_data(df, dataset_name):

    print("\n========== VALIDATION:", dataset_name, "==========")

    required_columns = [
        "ProviderName",
        "ServiceName",
        "BillingCurrency",
        "ChargePeriodStart",
        "BilledCost"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{dataset_name} missing columns: {missing_columns}"
        )

    print("\nRequired columns are available.")

    # Missing value report
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Check data types
    print("\nData Types:")
    print(df.dtypes)

    # Check missing provider names
    print("\nMissing Provider Names:")
    print(df["ProviderName"].isnull().sum())

    # Check missing service names
    print("\nMissing Service Names:")
    print(df["ServiceName"].isnull().sum())

    # Check missing currency
    print("\nMissing Currency:")
    print(df["BillingCurrency"].isnull().sum())

    # Check invalid cost records
    print("\nInvalid Cost Values:")
    print(df["BilledCost"].isnull().sum())

    # Check negative costs
    print("\nNegative Cost Records:")
    print((df["BilledCost"] < 0).sum())

    # Check invalid dates
    print("\nInvalid Charge Start Dates:")
    print(df["ChargePeriodStart"].isnull().sum())

    # Check duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    print("\nValidation completed for", dataset_name)



#  Combine AWS and AZURE Data


def combine_cloud_data(aws_focus, azure_focus):

    print("\nCombining  Data")

    # Combine both standardized datasets
    cloud_data = pd.concat(
        [aws_focus, azure_focus],
        ignore_index=True,
        sort=False
    )

    print("AWS and Azure data combined successfully!")

    print("AWS Records:", len(aws_focus))
    print("Azure Records:", len(azure_focus))
    print("Combined Records:", len(cloud_data))

    return cloud_data



#  Store FOCUS Data


def save_focus_data(aws_focus, azure_focus, cloud_data):

   
    # Storing AWS FOCUS data
    aws_focus.to_parquet( "datasets/processed/aws_focus.parquet"),
        
    

    # Storing Azure FOCUS data
    azure_focus.to_parquet("datasets/processed/azure_focus.parquet"),
        
    

    # Storing combined FOCUS data
    cloud_data.to_parquet("datasets/processed/combined_focus.parquet"),
        
  

    print("\nAll FOCUS datasets saved successfully!")




def main():

   
    print("FOCUS Standardization Begins")
    

    #  Load AWS and Azure data
    aws = load_aws_data()
    azure = load_azure_data()

    #  Standardize AWS data
    aws_focus = standardize_aws_data(aws)

    #  Standardize Azure data
    azure_focus = standardize_azure_data(azure)

    #  Validate AWS data
    validate_focus_data(aws_focus, "AWS")

    #  Validate Azure data
    validate_focus_data(azure_focus, "Azure")

    #  Combine both datasets
    cloud_data = combine_cloud_data(
        aws_focus,
        azure_focus
    )

    #  Validate combined dataset
    validate_focus_data(
        cloud_data,
        "Combined Cloud Data"
    )

    # Save all standardized datasets
    save_focus_data(
        aws_focus,
        azure_focus,
        cloud_data
    )

    
    print("FOCUS Standardization Completed")
    


# Execute main function
if __name__ == "__main__":
    main()
