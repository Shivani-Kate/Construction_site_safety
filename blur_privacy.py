from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8n.pt")

# Read input image
image = cv2.imread(r"C:\Users\USER\Desktop\construction_safetysite\input_img.jpg")

if image is None:
    print("Error: Image not found")
    exit()

# Run person detection
results = model(image)

for result in results:
    for box in result.boxes:
        cls = int(box.cls[0])
        label = model.names[cls]

        # Blur only PERSON (mother + child)
        if label == "person":
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Safety check
            if x1 < 0 or y1 < 0:
                continue

            roi = image[y1:y2, x1:x2]

            if roi.size == 0:
                continue

            # Strong blur for privacy
            blurred_roi = cv2.GaussianBlur(roi, (99, 99), 30)

            # Replace only person area
            image[y1:y2, x1:x2] = blurred_roi

# Save output
cv2.imwrite("output_blurred.jpg", image)
print("Privacy protected image saved as output_blurred.jpg")
