
import cv2

from src.detector import ShelfDetector


# Create detector object
detector = ShelfDetector()


# Input image
image_path = "assets/sample_shelf.jpg"


# Detect objects
output_image, counts, total = detector.detect_objects(image_path)


# Print results
print("\n========== SHELF DETECTION RESULTS ==========")

print("Total objects detected:", total)

print("\nCategory-wise count:")

for name, count in counts.items():

    print(name, ":", count)


# Display detected image
cv2.imshow("ShelfSight AI - Detection", output_image)

cv2.waitKey(0)

cv2.destroyAllWindows()
