
-- Provider-wise cloud cost analysis

SELECT
    ProviderName,
    BillingCurrency,
    COUNT(*) AS TotalRecords,
    SUM(BilledCost) AS TotalCost

FROM {{ ref('stg_cloud_costs') }}

GROUP BY
    ProviderName,
    BillingCurrency

ORDER BY TotalCost DESC



