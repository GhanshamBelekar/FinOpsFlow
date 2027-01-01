
import pandas as pd
from sklearn.ensemble import IsolationForest





data = pd.read_csv(
    "datasets/power_BI_data/daily_anomaly_costs.csv"
)

print("Starting Cloud Cost Anomaly Detection...")

#  Create an empty list for results
results = []

# Analyse each provider and service separately
groups = data.groupby(
    ["ProviderName", "CostTarget", "BillingCurrency"]
)

for name, group in groups:

    # Skip groups with less than 10 records
    if len(group) < 10:
        continue

    # Create the Isolation Forest model
    model = IsolationForest(
        contamination=0.10,
        random_state=42
    )

    #  Train the model using daily cost
    group = group.copy()

    group["Prediction"] = model.fit_predict(
        group[["DailyCost"]]
    )

    # Identify unusual costs
    median_cost = group["DailyCost"].median()

    group["AnomalyStatus"] = "Normal"

    group.loc[
        (group["Prediction"] == -1) &
        (group["DailyCost"] > median_cost),
        "AnomalyStatus"
    ] = "High Cost Anomaly"

    results.append(group)

# Combine all results
if results:

    final_data = pd.concat(results, ignore_index=True)



    final_data.to_csv(
        "datasets/power_BI_data/cloud_cost_anomalies.csv",
        index=False
    )

    #  Display results
    print("\nAnomaly Detection Results:")
    print(final_data[
        final_data["AnomalyStatus"] == "High Cost Anomaly"
    ])

    print("\nTotal Records:", len(final_data))

    print(
        "Total Anomalies:",
        len(final_data[
            final_data["AnomalyStatus"] == "High Cost Anomaly"
        ])
    )

    print("\nAnomaly detection completed successfully!")

else:
    print("Not enough records for anomaly detection.")