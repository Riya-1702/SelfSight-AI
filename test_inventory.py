
from src.inventory import InventoryManager

# Sample YOLO detection results
detected_counts = {
    "bottle": 20,
    "cup": 3,
    "apple": 2
}

# Create inventory manager
manager = InventoryManager()

# Check inventory
inventory_report = manager.check_inventory(
    detected_counts
)

print("\n========== INVENTORY REPORT ==========")
print(inventory_report.to_string(index=False))
