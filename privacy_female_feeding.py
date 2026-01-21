# from ultralytics import YOLO
# import cv2
# import numpy as np

# pose_model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8n-pose.pt")
# cap = cv2.VideoCapture(r"C:\Users\USER\Desktop\construction_safetysite\blur_privacy.mp4.mp4")

# w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# fps = cap.get(cv2.CAP_PROP_FPS)

# out = cv2.VideoWriter(
#     "output_privacy_video.mp4",
#     cv2.VideoWriter_fourcc(*"mp4v"),
#     fps,
#     (w, h)
# )

# print("Processing video...")

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = pose_model(frame, conf=0.4)[0]

#     if results.boxes is None or results.keypoints is None:
#         out.write(frame)
#         continue

#     for i in range(len(results.boxes)):

#         box = results.boxes[i].xyxy[0].cpu().numpy().astype(int)
#         kpt = results.keypoints[i].xy.cpu().numpy()

#         if kpt.shape[0] < 13:
#             continue

#         x1, y1, x2, y2 = box
#         x1, y1 = max(0, x1), max(0, y1)
#         x2, y2 = min(frame.shape[1]-1, x2), min(frame.shape[0]-1, y2)

#         if x2 <= x1 or y2 <= y1:
#             continue

#         # ---- KEYPOINTS ----
#         nose = kpt[0]
#         ls, rs = kpt[5], kpt[6]
#         le, re = kpt[7], kpt[8]
#         lw, rw = kpt[9], kpt[10]
#         lh, rh = kpt[11], kpt[12]

#         # Skip missing
#         if np.any(nose == 0) or np.any(ls == 0) or np.any(lh == 0):
#             continue

#         # ---- LOGIC 1: Sitting / Squatting ----
#         torso_height = abs(lh[1] - ls[1])
#         sitting = torso_height < 120

#         # ---- LOGIC 2: Body Bent Forward ----
#         bent_forward = nose[1] > ls[1]

#         # ---- LOGIC 3: Head Close to Chest (feeding posture) ----
#         chest_x = (ls[0] + rs[0]) / 2
#         chest_y = (ls[1] + lh[1]) / 2
#         head_chest_dist = np.linalg.norm([nose[0] - chest_x, nose[1] - chest_y])
#         head_near_chest = head_chest_dist < 120

#         # ---- LOGIC 4: Arms close to body ----
#         arm_compact = (
#             abs(lw[0] - chest_x) < 120 and
#             abs(rw[0] - chest_x) < 120
#         )

#         # ---- FINAL FEEDING DECISION ----
#         mother_feeding = sitting and bent_forward and head_near_chest and arm_compact

#         if mother_feeding:
#             roi = frame[y1:y2, x1:x2]
#             if roi.size == 0:
#                 continue

#             blurred = cv2.GaussianBlur(roi, (99, 99), 40)
#             frame[y1:y2, x1:x2] = blurred

#             cv2.putText(
#                 frame,
#                 "Privacy Protected (Feeding)",
#                 (x1, y1 - 10),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.6,
#                 (0, 0, 255),
#                 2
#             )

#     out.write(frame)
#     cv2.imshow("Privacy Protection", cv2.resize(frame, (960, 540)))
#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# out.release()
# cv2.destroyAllWindows()
# print("Privacy video saved successfully")
from ultralytics import YOLO
import cv2
import numpy as np

# ---------------- LOAD POSE MODEL ----------------
pose_model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8n-pose.pt")

# ---------------- LOAD VIDEO ----------------
cap = cv2.VideoCapture(r"C:\Users\USER\Desktop\construction_safetysite\blur_privacy.mp4.mp4")

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# ---------------- OUTPUT VIDEO ----------------
out = cv2.VideoWriter(
    "output_privacy_video.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (w, h)
)

print("Processing video...")

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = pose_model(frame, conf=0.4)[0]

    if results.boxes is None or results.keypoints is None:
        out.write(frame)
        continue

    for i in range(len(results.boxes)):

        box = results.boxes[i].xyxy[0].cpu().numpy().astype(int)
        kpt = results.keypoints[i].xy.cpu().numpy()

        # Need full body keypoints
        if kpt.shape[0] < 13:
            continue

        x1, y1, x2, y2 = box
        x1, y1 = max(0, x1), max(0, y1)
        x2, y2 = min(frame.shape[1]-1, x2), min(frame.shape[0]-1, y2)

        if x2 <= x1 or y2 <= y1:
            continue

        # ---------------- KEYPOINTS ----------------
        nose = kpt[0]
        ls, rs = kpt[5], kpt[6]
        lw, rw = kpt[9], kpt[10]
        lh, rh = kpt[11], kpt[12]

        # Skip if keypoints missing
        if (
            np.any(nose == 0) or
            np.any(ls == 0) or
            np.any(rs == 0) or
            np.any(lh == 0) or
            np.any(rh == 0)
        ):
            continue

        # ==================================================
        # 1️⃣ GENDER CHECK (FEMALE ONLY – SILHOUETTE BASED)
        # ==================================================
        shoulder_width = abs(ls[0] - rs[0])
        hip_width = abs(lh[0] - rh[0])

        female_candidate = hip_width >= shoulder_width * 0.9

        if not female_candidate:
            continue  # MALE → NO BLUR

        # ==================================================
        # 2️⃣ FEEDING POSTURE DETECTION
        # ==================================================

        # Sitting / squatting
        torso_height = abs(lh[1] - ls[1])
        sitting = torso_height < 120

        # Body bent forward
        bent_forward = nose[1] > ls[1]

        # Head close to chest
        chest_x = (ls[0] + rs[0]) / 2
        chest_y = (ls[1] + lh[1]) / 2
        head_chest_dist = np.linalg.norm([
            nose[0] - chest_x,
            nose[1] - chest_y
        ])
        head_near_chest = head_chest_dist < 120

        # Arms close to body
        arm_compact = (
            abs(lw[0] - chest_x) < 120 and
            abs(rw[0] - chest_x) < 120
        )

        # ==================================================
        # 3️⃣ FINAL DECISION
        # ==================================================
        mother_feeding = (
            sitting and
            bent_forward and
            head_near_chest and
            arm_compact
        )

        # ==================================================
        # 4️⃣ APPLY PRIVACY BLUR (ONLY HERE)
        # ==================================================
        if mother_feeding:
            roi = frame[y1:y2, x1:x2]
            if roi.size == 0:
                continue

            blurred = cv2.GaussianBlur(roi, (99, 99), 40)
            frame[y1:y2, x1:x2] = blurred

            cv2.putText(
                frame,
                "Women Privacy Protected",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

    out.write(frame)

    display = cv2.resize(frame, (960, 540))
    cv2.imshow("Women Privacy Protection", display)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ---------------- CLEANUP ----------------
cap.release()
out.release()
cv2.destroyAllWindows()
print("Privacy video saved successfully")
