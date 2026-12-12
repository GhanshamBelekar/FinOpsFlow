# Azure Billing Dataset

- Total rows: 580
- Total columns: 15
- Missing values: 120
- Duplicate records: 0
- Currency: INR
- Subscription: Contoso Production
- Azure Region: centralindia

## Important Columns

- Date: Date of the billing record.
- SubscriptionName: Name of the Azure subscription.
- ResourceGroup: Group containing related Azure resources.
- ResourceId: Unique identifier of the Azure resource.
- MeterCategory: Azure service category.
- MeterSubCategory: Subcategory of the Azure service.
- MeterName: Name of the specific Azure service meter.
- Quantity: Amount of service consumed.
- UnitOfMeasure: Unit used to measure resource consumption.
- CostInBillingCurrency: Cost of the resource in the billing currency.
- BillingCurrency: Currency used for billing.
- PricingModel: Pricing model, such as OnDemand or Reservation.
- ChargeType: Type of billing charge.
- ResourceLocation: Azure region where the resource is deployed.
- Tags: Resource tags containing information such as environment and ownership.

## Azure Cost Analysis

Total Azure Cost: INR 206,691.05

Service-wise Cost Distribution:

- Virtual Machines: INR 62,480.02 (30.23%)
- Storage: INR 48,581.62 (23.50%)
- Log Analytics: INR 35,024.08 (16.95%)
- Bandwidth: INR 17,330.49 (8.38%)
- Azure App Service: INR 16,801.33 (8.13%)
- SQL Database: INR 14,244.92 (6.89%)
- NAT Gateway: INR 11,927.33 (5.77%)
- Virtual Network: INR 302.26 (0.15%)

## Key Observations

- Virtual Machines contribute the highest share of Azure expenditure.
- Storage is the second-largest cost contributor.
- Log Analytics also accounts for a significant portion of the total expenditure.
- Missing values are present in the Tags column.
- No duplicate records were identified.
- The dataset contains both OnDemand and Reservation pricing models.