
import pandas as pd

from sklearn.ensemble import RandomForestRegressor


class DemandForecaster:

    def __init__(self, sales_path="data/sales.csv"):

        self.sales_path = sales_path

        self.data = pd.read_csv(sales_path)

        self.data["date"] = pd.to_datetime(
            self.data["date"]
        )

        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

    # Create features for machine learning
    def create_features(self, df):

        df = df.copy()

        df = df.sort_values("date")

        df["day_of_week"] = df["date"].dt.dayofweek

        df["lag_1"] = df["units_sold"].shift(1)
        df["lag_2"] = df["units_sold"].shift(2)
        df["lag_3"] = df["units_sold"].shift(3)

        df["rolling_mean"] = (
            df["units_sold"]
            .shift(1)
            .rolling(window=3)
            .mean()
        )

        return df.dropna()

    # Train model and predict future demand
    def forecast_demand(self, product, days=7):

        product_data = self.data[
            self.data["product"] == product
        ].copy()

        product_data = product_data.sort_values("date")

        if len(product_data) < 8:
            raise ValueError(
                "At least 8 sales records are required."
            )

        training_data = self.create_features(
            product_data
        )

        features = [
            "day_of_week",
            "lag_1",
            "lag_2",
            "lag_3",
            "rolling_mean"
        ]

        X = training_data[features]

        y = training_data["units_sold"]

        # Train Random Forest
        self.model.fit(X, y)

        # Prepare historical values for forecasting
        history = product_data["units_sold"].tolist()

        last_date = product_data["date"].max()

        predictions = []

        for i in range(1, days + 1):

            future_date = last_date + pd.Timedelta(days=i)

            input_data = pd.DataFrame([{
                "day_of_week": future_date.dayofweek,
                "lag_1": history[-1],
                "lag_2": history[-2],
                "lag_3": history[-3],
                "rolling_mean": sum(history[-3:]) / 3
            }])

            predicted_sales = self.model.predict(
                input_data[features]
            )[0]

            predicted_sales = max(
                0, round(predicted_sales)
            )

            predictions.append({
                "Date": future_date.date(),
                "Product": product,
                "Predicted Demand": predicted_sales
            })

            # Add prediction to history for next forecast
            history.append(predicted_sales)

        return pd.DataFrame(predictions)
