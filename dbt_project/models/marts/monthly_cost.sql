
-- Monthly cloud cost analysis

SELECT
    ProviderName,
    BillingCurrency,

    DATE_TRUNC(
        'month',
        CAST(ChargePeriodStart AS TIMESTAMP)
    ) AS BillingMonth,

    SUM(BilledCost) AS MonthlyCost,
    COUNT(*) AS TotalRecords

FROM {{ ref('stg_cloud_costs') }}

WHERE ChargePeriodStart IS NOT NULL

GROUP BY
    ProviderName,
    BillingCurrency,
    BillingMonth

ORDER BY BillingMonth
