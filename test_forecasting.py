
from src.forecasting import DemandForecaster


# Create forecasting object
forecaster = DemandForecaster()


# Predict next 7 days
forecast = forecaster.forecast_demand(
    product="Water Bottle",
    days=7
)


print("\n========== DEMAND FORECAST ==========")

print(forecast.to_string(index=False))

print("\nTotal predicted demand:")

print(forecast["Predicted Demand"].sum(), "units")
