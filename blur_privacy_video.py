from ultralytics import YOLO
import cv2
# Load YOLO person detection model

model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8n.pt")

# Load CCTV video

video_path = r"C:\Users\USER\Desktop\construction_safetysite\blur_privacy.mp4.mp4"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()


# Video writer (original quality)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter("output_blurred_video.mp4", fourcc, fps, (width, height))

print("Processing CCTV video... Press Q to quit")


# Main loop

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run detection
    results = model(frame, conf=0.5)

    for result in results:
        for box in result.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            # Blur ONLY person (mother + child)
            if label == "person":
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Bound safety
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(frame.shape[1], x2), min(frame.shape[0], y2)

                roi = frame[y1:y2, x1:x2]
                if roi.size == 0:
                    continue

                # Strong blur for privacy
                blurred_roi = cv2.GaussianBlur(roi, (99, 99), 30)

                # Replace only person area
                frame[y1:y2, x1:x2] = blurred_roi

    
    # Save original-resolution frame
    
    out.write(frame)

    # Resize ONLY for display
   
    display_frame = cv2.resize(frame, (960, 540))

    # Show video
    cv2.imshow("CCTV Privacy Protection", display_frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# Cleanup

cap.release()
out.release()
cv2.destroyAllWindows()

print("Privacy-protected video saved as output_blurred_video.mp4")
