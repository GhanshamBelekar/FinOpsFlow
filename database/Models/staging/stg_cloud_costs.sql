SELECT

    ProviderName,
    BillingAccountId,
    ServiceName,
    ServiceCategory,
    BillingCurrency,
    ChargePeriodStart,
    ChargePeriodEnd,
    BilledCost,
    EffectiveCost,
    ResourceId,
    UsageAmount,
    Region

FROM {{ source('finopsflow_source', 'cloud_cost') }}