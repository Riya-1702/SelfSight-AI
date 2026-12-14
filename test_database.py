
from src.database import ShelfDatabase
from src.inventory import InventoryManager


# Sample detection results
detected_counts = {
    "bottle": 20,
    "cup": 3,
    "apple": 2
}

# Generate inventory report
manager = InventoryManager()

report = manager.check_inventory(detected_counts)

# Create database object
database = ShelfDatabase()

# Save report
database.save_report(
    report,
    "sample_shelf.jpg"
)

print("\nReport saved successfully!")

# Retrieve saved history
history = database.get_history()

print("\n========== SAVED INVENTORY HISTORY ==========")

print(history.to_string(index=False))
