
-- Staging model for standardized cloud billing data

SELECT

    ProviderName,
    BillingAccountID,
    ServiceName,
    ServiceCategory,
    BillingCurrency,
    ChargePeriodStart,
    ChargePeriodEnd,
    BilledCost,
    EffectiveCost

FROM {{ source('finopsflow_source', 'cloud_cost') }}
