
import pandas as pd
import random
from datetime import date, timedelta

random.seed(42)

# Generate 30 days of sample sales data for every product
products = {
    "Water Bottle": 25,
    "Cup": 18,
    "Apple": 30,
    "Banana": 28,
    "Orange": 20,
    "Broccoli": 12
}

end_date = date.today()
start_date = end_date - timedelta(days=29)

dates = [
    start_date + timedelta(days=i)
    for i in range(30)
]

records = []

for product, base_demand in products.items():

    for i, current_date in enumerate(dates):

        # Small daily variation and gradual demand trend
        variation = random.randint(-5, 5)
        trend = i // 10

        units_sold = max(1, base_demand + variation + trend)

        records.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "product": product,
            "units_sold": units_sold
        })

sales_df = pd.DataFrame(records)

sales_df.to_csv("data/sales.csv", index=False)

print("Sales dataset generated successfully!")
print("Products:", sales_df["product"].unique())
print("Total records:", len(sales_df))
print("\nRecords per product:")
print(sales_df.groupby("product").size())
print("\nDataset preview:")
print(sales_df.head(10))
