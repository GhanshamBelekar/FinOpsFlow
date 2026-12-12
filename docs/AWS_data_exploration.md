# AWS Billing Dataset

- Total rows: 570
- Total columns: 15
- Missing values: 540
- Duplicate records: 0

## Important Columns

- Line Item ID: Unique identifier for each billing record.
- Usage Start Date: Date and time when AWS resource usage started.
- Usage Account ID: AWS account associated with the usage.
- Line Item Type: Type of billing record, such as Usage or Tax.
- Product Code: Name of the AWS service.
- Usage Type: Type of resource usage.
- Operation: AWS operation associated with the usage.
- Resource ID: Identifier of the AWS resource.
- Usage Amount: Amount of AWS service consumed.
- Unblended Cost: Cost associated with the resource usage.
- Currency Code: Currency used for billing.
- Pricing Term: Pricing agreement or term.
- Region: AWS region where the service is used.
- Resource Name: Name assigned to the AWS resource.
- Environment: Environment tag, such as prod, dev, or staging.

## AWS Cost Analysis

- Total AWS Cost: $5,038.52
- Highest Cost Service: Amazon EC2
- Second Highest Cost Service: Amazon S3
- Third Highest Cost Service: Amazon CloudWatch

## Key Observations

- Amazon EC2 contributes the highest share of AWS expenditure.
- Amazon S3 is the second-largest cost contributor.
- Amazon CloudWatch also accounts for a significant portion of the total expenditure.
- Production accounts for the majority of environment-tagged expenditure.
- Missing values are mainly present in resource names, environment tags, resource IDs, usage types, pricing terms, and region   information
- No duplicate records were identified.
- The dataset contains Usage and Tax billing records.
- OnDemand is the pricing term for records where pricing information is available.