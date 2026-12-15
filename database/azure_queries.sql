---AZURE Overview:::


--  Total Azure  records
SELECT COUNT(*) AS total_azure_records
FROM azure_billing;
  
--  Azure Data
SELECT *
FROM azure_billing
LIMIT 10;



--- Cost Analysis
--  Total expenditure (INR)
SELECT SUM("CostInBillingCurrency") AS total_azure_cost
FROM azure_billing;

--   service-wise expenditure
SELECT
    "MeterCategory" AS service,
    SUM("CostInBillingCurrency") AS total_cost
FROM azure_billing
GROUP BY "MeterCategory"
ORDER BY total_cost DESC;

--   monthly expenditure
SELECT
    "Date" AS billing_Date,
    SUM("CostInBillingCurrency") AS monthly_cost
FROM azure_billing
GROUP BY billing_Date
ORDER BY billing_Date;---AZURE Overview:::


--  Total Azure  records
SELECT COUNT(*) AS total_azure_records
FROM azure_billing;
  
--  Azure Data
SELECT *
FROM azure_billing
LIMIT 10;



--- Cost Analysis
--  Total expenditure (INR)
SELECT SUM("CostInBillingCurrency") AS total_azure_cost
FROM azure_billing;

--   service-wise expenditure
SELECT
    "MeterCategory" AS service,
    SUM("CostInBillingCurrency") AS total_cost
FROM azure_billing
GROUP BY "MeterCategory"
ORDER BY total_cost DESC;

--   monthly expenditure
SELECT
    Date AS billing_Date,
    SUM("CostInBillingCurrency") AS monthly_cost
FROM azure_billing
GROUP BY billing_Date
ORDER BY billing_Date;