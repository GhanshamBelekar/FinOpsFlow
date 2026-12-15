---AWS Overview::::::::


--  Total AWS  records
SELECT COUNT(*) AS total_aws_records
FROM aws_billing;


--  AWS Data
SELECT *
FROM aws_billing
LIMIT 10;


--- Cost Analysis


--  Total expenditure (USD)
SELECT SUM("lineItem/UnblendedCost") AS total_aws_cost
FROM aws_billing;

--   service-wise expenditure
SELECT
    "lineItem/ProductCode" AS service,
    SUM("lineItem/UnblendedCost") AS total_cost
FROM aws_billing
GROUP BY "lineItem/ProductCode"
ORDER BY total_cost DESC;

--   monthly expenditure
SELECT
     "lineItem/UsageStartDate" AS billing_Date,
    SUM("lineItem/UnblendedCost") AS monthly_cost
FROM aws_billing
GROUP BY billing_Date
ORDER BY billing_Date;




















