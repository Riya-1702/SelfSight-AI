
import pandas as pd


class InventoryManager:

    def __init__(self, inventory_path="data/inventory.csv"):
        self.inventory_path = inventory_path
        self.inventory = pd.read_csv(inventory_path)

    def check_inventory(self, detected_counts):

        results = []

        for _, item in self.inventory.iterrows():

            product = item["product"]
            detection_class = item["detection_class"]
            reorder_level = int(item["reorder_level"])
            unit_price = float(item["unit_price"])

            # Get detected quantity from YOLO
            shelf_count = detected_counts.get(
                detection_class, 0
            )

            # Check stock status
            if shelf_count <= reorder_level:
                status = "Low Stock"
            else:
                status = "Sufficient Stock"

            results.append({
                "Product": product,
                "Shelf Count": shelf_count,
                "Reorder Level": reorder_level,
                "Unit Price": unit_price,
                "Status": status
            })

        return pd.DataFrame(results)
