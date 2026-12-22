
-- Service-wise cloud cost analysis

SELECT
    ProviderName,
    ServiceName,
    BillingCurrency,

    SUM(BilledCost) AS TotalCost,
    COUNT(*) AS TotalRecords

FROM {{ ref('stg_cloud_costs') }}

GROUP BY
    ProviderName,
    ServiceName,
    BillingCurrency

ORDER BY TotalCost DESC
