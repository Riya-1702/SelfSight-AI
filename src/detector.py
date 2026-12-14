
from ultralytics import YOLO
import cv2


class ShelfDetector:

    def __init__(self):

        # Load pretrained YOLO model
        self.model = YOLO("yolov8n.pt")

    def detect_objects(self, image_path):

        # Read image
        image = cv2.imread(image_path)

        if image is None:
            raise ValueError("Image could not be loaded!")

        # Perform object detection
        results = self.model(image)

        result = results[0]

        # Draw bounding boxes
        output_image = result.plot()

        # Store object counts
        object_counts = {}

        for box in result.boxes:

            class_id = int(box.cls[0])

            class_name = self.model.names[class_id]

            object_counts[class_name] = (
                object_counts.get(class_name, 0) + 1
            )

        # Total detected objects
        total_objects = sum(object_counts.values())

        return output_image, object_counts, total_objects
