# # # # # # from ultralytics import YOLO
# # # # # # import cv2

# # # # # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# # # # # # cap = cv2.VideoCapture(r"C:\Users\USER\Desktop\construction_safetysite\input.mp4.mp4")

# # # # # # print("Model classes:", model.names)

# # # # # # def iou(boxA, boxB):
# # # # # #     xA = max(boxA[0], boxB[0])
# # # # # #     yA = max(boxA[1], boxB[1])
# # # # # #     xB = min(boxA[2], boxB[2])
# # # # # #     yB = min(boxA[3], boxB[3])

# # # # # #     inter = max(0, xB - xA) * max(0, yB - yA)
# # # # # #     areaA = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
# # # # # #     areaB = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

# # # # # #     return inter / (areaA + areaB - inter + 1e-6)

# # # # # # while True:
# # # # # #     ret, frame = cap.read()
# # # # # #     if not ret:
# # # # # #         break

# # # # # #     results = model(frame, conf=0.4, iou=0.5)[0]

# # # # # #     persons = []
# # # # # #     helmets = []
# # # # # #     ppes = []

# # # # # #     if results.boxes is not None:
# # # # # #         for box in results.boxes:
# # # # # #             cls = int(box.cls[0])
# # # # # #             label = model.names[cls].lower()
# # # # # #             x1, y1, x2, y2 = map(int, box.xyxy[0])

# # # # # #             if label == "person":
# # # # # #                 persons.append((x1, y1, x2, y2))
# # # # # #             elif label == "helmet":
# # # # # #                 helmets.append((x1, y1, x2, y2))
# # # # # #             elif label in ["vest", "ppe"]:
# # # # # #                 ppes.append((x1, y1, x2, y2))

# # # # # #     # -------- PER PERSON SAFETY CHECK --------
# # # # # #     for (x1, y1, x2, y2) in persons:

# # # # # #         has_helmet = any(iou((x1,y1,x2,y2), h) > 0.1 for h in helmets)
# # # # # #         has_ppe = any(iou((x1,y1,x2,y2), p) > 0.1 for p in ppes)

# # # # # #         # Draw person box
# # # # # #         color = (0,255,0) if has_helmet and has_ppe else (0,0,255)
# # # # # #         cv2.rectangle(frame, (x1,y1), (x2,y2), color, 3)

# # # # # #         # Alerts per person
# # # # # #         y_text = y1 - 10
# # # # # #         if not has_helmet:
# # # # # #             cv2.putText(frame, "NO HELMET",
# # # # # #                         (x1, y_text),
# # # # # #                         cv2.FONT_HERSHEY_SIMPLEX,
# # # # # #                         0.7, (0,0,255), 2)
# # # # # #             y_text -= 25

# # # # # #         if not has_ppe:
# # # # # #             cv2.putText(frame, "NO PPE",
# # # # # #                         (x1, y_text),
# # # # # #                         cv2.FONT_HERSHEY_SIMPLEX,
# # # # # #                         0.7, (0,0,255), 2)

# # # # # #     # Resize only for display
# # # # # #     display = cv2.resize(frame, (960, 540))
# # # # # #     cv2.imshow("PPE Detection", display)

# # # # # #     if cv2.waitKey(1) & 0xFF == ord('q'):
# # # # # #         break

# # # # # # cap.release()
# # # # # # cv2.destroyAllWindows()
# # # # # # from ultralytics import YOLO
# # # # # # import cv2

# # # # # # # ---------------- LOAD PPE MODEL ----------------
# # # # # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")

# # # # # # # ---------------- OPEN LAPTOP CAMERA ----------------
# # # # # # cap = cv2.VideoCapture(0)  # 0 = laptop webcam

# # # # # # if not cap.isOpened():
# # # # # #     print("Error: Cannot access laptop camera")
# # # # # #     exit()

# # # # # # print("Laptop camera started (acting as CCTV)...")
# # # # # # print("Model classes:", model.names)

# # # # # # # ---------------- MAIN LOOP ----------------
# # # # # # while True:
# # # # # #     ret, frame = cap.read()
# # # # # #     if not ret:
# # # # # #         break

# # # # # #     # Run PPE detection
# # # # # #     results = model(frame, conf=0.4, iou=0.5)[0]

# # # # # #     if results.boxes is not None:

# # # # # #         for box in results.boxes:
# # # # # #             cls = int(box.cls[0])
# # # # # #             conf = float(box.conf[0])
# # # # # #             label = model.names[cls]

# # # # # #             x1, y1, x2, y2 = map(int, box.xyxy[0])

# # # # # #             # ---------------- DRAW BOX ----------------
# # # # # #             cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

# # # # # #             cv2.putText(
# # # # # #                 frame,
# # # # # #                 f"{label} {conf:.2f}",
# # # # # #                 (x1, y1 - 10),
# # # # # #                 cv2.FONT_HERSHEY_SIMPLEX,
# # # # # #                 0.6,
# # # # # #                 (0, 255, 0),
# # # # # #                 2
# # # # # #             )

# # # # # #             # ---------------- ALERT LOGIC ----------------
# # # # # #             if label.lower() in ["no_helmet", "no_vest", "no_ppe"]:
# # # # # #                 cv2.putText(
# # # # # #                     frame,
# # # # # #                     "⚠ PPE VIOLATION",
# # # # # #                     (x1, y2 + 25),
# # # # # #                     cv2.FONT_HERSHEY_SIMPLEX,
# # # # # #                     0.7,
# # # # # #                     (0, 0, 255),
# # # # # #                     2
# # # # # #                 )

# # # # # #     # ---------------- DISPLAY (RESIZED) ----------------
# # # # # #     display = cv2.resize(frame, (960, 540))
# # # # # #     cv2.imshow("CCTV PPE Detection (Laptop Camera)", display)

# # # # # #     if cv2.waitKey(1) & 0xFF == ord('q'):
# # # # # #         break

# # # # # # # ---------------- CLEANUP ----------------
# # # # # # cap.release()
# # # # # # cv2.destroyAllWindows()
# # # # # # print("Camera closed")
# # # # # from ultralytics import YOLO
# # # # # import cv2

# # # # # # ---------------- LOAD MODEL ----------------
# # # # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")

# # # # # cap = cv2.VideoCapture(0)  # Laptop camera

# # # # # print("Model classes:", model.names)

# # # # # # ---------------- MAIN LOOP ----------------
# # # # # while True:
# # # # #     ret, frame = cap.read()
# # # # #     if not ret:
# # # # #         break

# # # # #     results = model(frame, conf=0.4)[0]

# # # # #     persons = []
# # # # #     helmets = []
# # # # #     vests = []

# # # # #     # ---------------- COLLECT DETECTIONS ----------------
# # # # #     if results.boxes is not None:
# # # # #         for box in results.boxes:
# # # # #             cls = int(box.cls[0])
# # # # #             label = model.names[cls]
# # # # #             x1, y1, x2, y2 = map(int, box.xyxy[0])

# # # # #             if label == "person":
# # # # #                 persons.append((x1, y1, x2, y2))
# # # # #             elif label == "helmet":
# # # # #                 helmets.append((x1, y1, x2, y2))
# # # # #             elif label in ["vest", "ppe"]:
# # # # #                 vests.append((x1, y1, x2, y2))

# # # # #     # ---------------- CHECK PPE FOR EACH PERSON ----------------
# # # # #     for (px1, py1, px2, py2) in persons:

# # # # #         has_helmet = False
# # # # #         has_vest = False

# # # # #         # Helmet inside person box
# # # # #         for (hx1, hy1, hx2, hy2) in helmets:
# # # # #             if hx1 > px1 and hx2 < px2 and hy1 > py1 and hy2 < py2:
# # # # #                 has_helmet = True

# # # # #         # Vest inside person box
# # # # #         for (vx1, vy1, vx2, vy2) in vests:
# # # # #             if vx1 > px1 and vx2 < px2 and vy1 > py1 and vy2 < py2:
# # # # #                 has_vest = True

# # # # #         # ---------------- ALERT LOGIC ----------------
# # # # #         if not has_helmet or not has_vest:
# # # # #             color = (0, 0, 255)  # RED
# # # # #             text = "ALERT: PPE MISSING"
# # # # #         else:
# # # # #             color = (0, 255, 0)  # GREEN
# # # # #             text = "PPE OK"

# # # # #         # Draw person box
# # # # #         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)

# # # # #         cv2.putText(
# # # # #             frame,
# # # # #             text,
# # # # #             (px1, py1 - 10),
# # # # #             cv2.FONT_HERSHEY_SIMPLEX,
# # # # #             0.7,
# # # # #             color,
# # # # #             2
# # # # #         )

# # # # #     # ---------------- DISPLAY ----------------
# # # # #     display = cv2.resize(frame, (960, 540))
# # # # #     cv2.imshow("CCTV PPE Detection", display)

# # # # #     if cv2.waitKey(1) & 0xFF == ord('q'):
# # # # #         break

# # # # # cap.release()
# # # # # cv2.destroyAllWindows()
# # # # from ultralytics import YOLO
# # # # import cv2
# # # # import math
# # # # from collections import defaultdict

# # # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# # # # cap = cv2.VideoCapture(0)

# # # # print("Model classes:", model.names)

# # # # # Track PPE presence over time
# # # # helmet_seen = defaultdict(int)
# # # # vest_seen = defaultdict(int)

# # # # ALERT_AFTER = 45   # ~1.5 seconds at 30 FPS

# # # # def center(box):
# # # #     x1, y1, x2, y2 = box
# # # #     return ((x1+x2)//2, (y1+y2)//2)

# # # # while True:
# # # #     ret, frame = cap.read()
# # # #     if not ret:
# # # #         break

# # # #     results = model(frame, conf=0.3)[0]

# # # #     persons, helmets, vests = [], [], []

# # # #     if results.boxes is not None:
# # # #         for box in results.boxes:
# # # #             label = model.names[int(box.cls[0])]
# # # #             coords = tuple(map(int, box.xyxy[0]))

# # # #             if label == "person":
# # # #                 persons.append(coords)
# # # #             elif label == "helmet":
# # # #                 helmets.append(coords)
# # # #             elif label in ["vest", "ppe"]:
# # # #                 vests.append(coords)

# # # #     for pid, p in enumerate(persons):
# # # #         px1, py1, px2, py2 = p
# # # #         pcx, pcy = center(p)
# # # #         ph = py2 - py1

# # # #         head_point = (pcx, py1 + int(0.15 * ph))
# # # #         body_point = (pcx, py1 + int(0.55 * ph))

# # # #         # Helmet detection (very relaxed)
# # # #         helmet_detected = any(
# # # #             math.dist(center(h), head_point) < 0.6 * ph
# # # #             for h in helmets
# # # #         )

# # # #         # Vest detection (very relaxed)
# # # #         vest_detected = any(
# # # #             math.dist(center(v), body_point) < 0.7 * ph
# # # #             for v in vests
# # # #         )

# # # #         if helmet_detected:
# # # #             helmet_seen[pid] = 0
# # # #         else:
# # # #             helmet_seen[pid] += 1

# # # #         if vest_detected:
# # # #             vest_seen[pid] = 0
# # # #         else:
# # # #             vest_seen[pid] += 1

# # # #         # ---- ALERT ONLY IF CONSISTENTLY MISSING ----
# # # #         if helmet_seen[pid] > ALERT_AFTER or vest_seen[pid] > ALERT_AFTER:
# # # #             color = (0, 0, 255)
# # # #             missing = []
# # # #             if helmet_seen[pid] > ALERT_AFTER:
# # # #                 missing.append("Helmet")
# # # #             if vest_seen[pid] > ALERT_AFTER:
# # # #                 missing.append("Vest")
# # # #             text = "Missing: " + ", ".join(missing)
# # # #         else:
# # # #             color = (0, 255, 0)
# # # #             text = "PPE OK"

# # # #         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
# # # #         cv2.putText(frame, text, (px1, py1 - 10),
# # # #                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# # # #     cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
# # # #     if cv2.waitKey(1) & 0xFF == ord("q"):
# # # #         break

# # # # cap.release()
# # # # cv2.destroyAllWindows()
# # # from ultralytics import YOLO
# # # import cv2
# # # from collections import defaultdict

# # # # -----------------------------
# # # # Load YOLO PPE detection model
# # # # -----------------------------
# # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# # # print("Model classes:", model.names)

# # # # -----------------------------
# # # # Video capture
# # # # -----------------------------
# # # cap = cv2.VideoCapture(0)

# # # # -----------------------------
# # # # Alert settings
# # # # -----------------------------
# # # ALERT_AFTER = 45   # ~1.5 seconds at 30 FPS

# # # # -----------------------------
# # # # PPE tracking
# # # # -----------------------------
# # # helmet_seen = defaultdict(int)
# # # vest_seen = defaultdict(int)

# # # # -----------------------------
# # # # Utility functions
# # # # -----------------------------
# # # def iou(boxA, boxB):
# # #     """Intersection over Union for two boxes"""
# # #     xA = max(boxA[0], boxB[0])
# # #     yA = max(boxA[1], boxB[1])
# # #     xB = min(boxA[2], boxB[2])
# # #     yB = min(boxA[3], boxB[3])

# # #     interArea = max(0, xB - xA) * max(0, yB - yA)
# # #     if interArea == 0:
# # #         return 0.0

# # #     boxAArea = (boxA[2]-boxA[0])*(boxA[3]-boxA[1])
# # #     boxBArea = (boxB[2]-boxB[0])*(boxB[3]-boxB[1])

# # #     return interArea / float(boxAArea + boxBArea - interArea)

# # # # -----------------------------
# # # # Main loop
# # # # -----------------------------
# # # while True:
# # #     ret, frame = cap.read()
# # #     if not ret:
# # #         break

# # #     # Run detection (use tracking for consistent IDs)
# # #     results = model.track(frame, conf=0.3)[0]

# # #     persons, helmets, vests = [], [], []

# # #     if results.boxes is not None:
# # #         for box in results.boxes:
# # #             label = model.names[int(box.cls[0])]
# # #             coords = tuple(map(int, box.xyxy[0]))
# # #             # Tiny box filter (optional)
# # #             w, h = coords[2]-coords[0], coords[3]-coords[1]
# # #             if w*h < 500:  # ignore too small
# # #                 continue

# # #             if label == "person":
# # #                 persons.append((coords, int(box.id)))  # coords + tracking ID
# # #             elif label == "helmet":
# # #                 helmets.append(coords)
# # #             elif label in ["vest", "ppe"]:
# # #                 vests.append(coords)

# # #     # Check PPE for each person
# # #     for p_box, pid in persons:
# # #         px1, py1, px2, py2 = p_box
# # #         ph = py2 - py1

# # #         # Define regions for PPE matching
# # #         helmet_region = (px1, py1, px2, py1 + int(0.3*ph))  # top 30% = head
# # #         vest_region = (px1, py1 + int(0.4*ph), px2, py1 + int(0.8*ph))  # middle 40-80% = body

# # #         # Helmet detection using IoU
# # #         helmet_detected = any(iou(h, helmet_region) > 0.3 for h in helmets)

# # #         # Vest detection using IoU
# # #         vest_detected = any(iou(v, vest_region) > 0.3 for v in vests)

# # #         # Update counters
# # #         helmet_seen[pid] = 0 if helmet_detected else helmet_seen[pid] + 1
# # #         vest_seen[pid] = 0 if vest_detected else vest_seen[pid] + 1

# # #         # Determine alert
# # #         missing_items = []
# # #         if helmet_seen[pid] > ALERT_AFTER:
# # #             missing_items.append("Helmet")
# # #         if vest_seen[pid] > ALERT_AFTER:
# # #             missing_items.append("Vest")

# # #         if missing_items:
# # #             color = (0, 0, 255)
# # #             text = "Missing: " + ", ".join(missing_items)
# # #         else:
# # #             color = (0, 255, 0)
# # #             text = "PPE OK"

# # #         # Draw bounding box and text
# # #         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
# # #         cv2.putText(frame, text, (px1, py1 - 10),
# # #                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# # #     # Show frame
# # #     cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
# # #     if cv2.waitKey(1) & 0xFF == ord("q"):
# # #         break

# # # cap.release()
# # # cv2.destroyAllWindows()
# # # from ultralytics import YOLO
# # # import cv2
# # # from collections import defaultdict
# # # import math

# # # # -----------------------------
# # # # Load YOLO PPE detection model
# # # # -----------------------------
# # # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# # # print("Model classes:", model.names)

# # # # -----------------------------
# # # # Video capture
# # # # -----------------------------
# # # cap = cv2.VideoCapture(0)

# # # # -----------------------------
# # # # Alert settings
# # # # -----------------------------
# # # ALERT_AFTER = 45   # ~1.5 seconds at 30 FPS

# # # # -----------------------------
# # # # PPE tracking
# # # # -----------------------------
# # # helmet_seen = defaultdict(int)
# # # vest_seen = defaultdict(int)

# # # # -----------------------------
# # # # Utility functions
# # # # -----------------------------
# # # def iou(boxA, boxB):
# # #     """Intersection over Union for two boxes"""
# # #     xA = max(boxA[0], boxB[0])
# # #     yA = max(boxA[1], boxB[1])
# # #     xB = min(boxA[2], boxB[2])
# # #     yB = min(boxA[3], boxB[3])
# # #     interArea = max(0, xB - xA) * max(0, yB - yA)
# # #     if interArea == 0:
# # #         return 0.0
# # #     boxAArea = (boxA[2]-boxA[0])*(boxA[3]-boxA[1])
# # #     boxBArea = (boxB[2]-boxB[0])*(boxB[3]-boxB[1])
# # #     return interArea / float(boxAArea + boxBArea - interArea)

# # # def center(box):
# # #     x1, y1, x2, y2 = box
# # #     return ((x1+x2)//2, (y1+y2)//2)

# # # # -----------------------------
# # # # Main loop
# # # # -----------------------------
# # # while True:
# # #     ret, frame = cap.read()
# # #     if not ret:
# # #         break

# # #     # Run detection (use tracking for consistent IDs)
# # #     results = model.track(frame, conf=0.5)[0]

# # #     persons, helmets, vests = [], [], []

# # #     if results.boxes is not None:
# # #         for box in results.boxes:
# # #             label = model.names[int(box.cls[0])]
# # #             coords = tuple(map(int, box.xyxy[0]))
# # #             w, h = coords[2]-coords[0], coords[3]-coords[1]

# # #             # Ignore very small detections
# # #             if w*h < 500:
# # #                 continue

# # #             if label == "person":
# # #                 persons.append((coords, int(box.id)))
# # #             elif label == "helmet":
# # #                 helmets.append(coords)
# # #             elif label in ["vest", "ppe"]:
# # #                 vests.append(coords)

# # #     for p_box, pid in persons:
# # #         px1, py1, px2, py2 = p_box
# # #         ph = py2 - py1
# # #         pcx, pcy = center(p_box)

# # #         # Define head/body regions (slightly smaller for stricter matching)
# # #         helmet_region = (px1 + int(0.05*(px2-px1)), py1, px2 - int(0.05*(px2-px1)), py1 + int(0.25*ph))
# # #         vest_region = (px1 + int(0.05*(px2-px1)), py1 + int(0.45*ph), px2 - int(0.05*(px2-px1)), py1 + int(0.8*ph))

# # #         # Helmet detection: IoU + distance + size check
# # #         helmet_detected = False
# # #         for h in helmets:
# # #             hw, hh = h[2]-h[0], h[3]-h[1]
# # #             if hw*hh < 0.02*ph*ph:  # helmet too small, ignore
# # #                 continue
# # #             if iou(h, helmet_region) > 0.3 and math.dist(center(h), center(helmet_region)) < 0.4*ph:
# # #                 helmet_detected = True
# # #                 break

# # #         # Vest detection: IoU + distance + size check
# # #         vest_detected = False
# # #         for v in vests:
# # #             vw, vh = v[2]-v[0], v[3]-v[1]
# # #             if vw*vh < 0.05*ph*ph:  # vest too small, ignore
# # #                 continue
# # #             if iou(v, vest_region) > 0.3 and math.dist(center(v), center(vest_region)) < 0.5*ph:
# # #                 vest_detected = True
# # #                 break

# # #         # Update counters
# # #         helmet_seen[pid] = 0 if helmet_detected else helmet_seen[pid] + 1
# # #         vest_seen[pid] = 0 if vest_detected else vest_seen[pid] + 1

# # #         # Determine alert
# # #         missing_items = []
# # #         if helmet_seen[pid] > ALERT_AFTER:
# # #             missing_items.append("Helmet")
# # #         if vest_seen[pid] > ALERT_AFTER:
# # #             missing_items.append("Vest")

# # #         if missing_items:
# # #             color = (0, 0, 255)
# # #             text = "Missing: " + ", ".join(missing_items)
# # #         else:
# # #             color = (0, 255, 0)
# # #             text = "PPE OK"

# # #         # Draw bounding box and text
# # #         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
# # #         cv2.putText(frame, text, (px1, py1 - 10),
# # #                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# # #     # Show frame
# # #     cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
# # #     if cv2.waitKey(1) & 0xFF == ord("q"):
# # #         break

# # # cap.release()
# # # cv2.destroyAllWindows()
# # from ultralytics import YOLO
# # import cv2
# # from collections import defaultdict, deque
# # import math

# # # -----------------------------
# # # Load YOLO PPE detection model
# # # -----------------------------
# # model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# # print("Model classes:", model.names)

# # # -----------------------------
# # # Video capture
# # # -----------------------------
# # cap = cv2.VideoCapture(0)

# # # -----------------------------
# # # Settings
# # # -----------------------------
# # ALERT_AFTER = 45          # Frames to trigger alert (~1.5s at 30 FPS)
# # SMOOTH_FRAMES = 5         # Frames for smoothing PPE detection
# # MIN_BOX_AREA = 400        # Minimum box area to ignore noise

# # # -----------------------------
# # # PPE tracking
# # # -----------------------------
# # helmet_seen = defaultdict(int)
# # vest_seen = defaultdict(int)

# # helmet_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))
# # vest_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))

# # # -----------------------------
# # # Utility functions
# # # -----------------------------
# # def iou(boxA, boxB):
# #     xA = max(boxA[0], boxB[0])
# #     yA = max(boxA[1], boxB[1])
# #     xB = min(boxA[2], boxB[2])
# #     yB = min(boxA[3], boxB[3])
# #     interArea = max(0, xB - xA) * max(0, yB - yA)
# #     if interArea == 0:
# #         return 0.0
# #     boxAArea = (boxA[2]-boxA[0])*(boxA[3]-boxA[1])
# #     boxBArea = (boxB[2]-boxB[0])*(boxB[3]-boxB[1])
# #     return interArea / float(boxAArea + boxBArea - interArea)

# # def center(box):
# #     x1, y1, x2, y2 = box
# #     return ((x1+x2)//2, (y1+y2)//2)

# # # -----------------------------
# # # Main loop
# # # -----------------------------
# # while True:
# #     ret, frame = cap.read()
# #     if not ret:
# #         break

# #     # Run YOLO tracking (lower confidence for stability)
# #     results = model.track(frame, conf=0.4)[0]

# #     persons, helmets, vests = [], [], []

# #     # Separate detections
# #     if results.boxes is not None:
# #         for box in results.boxes:
# #             label = model.names[int(box.cls[0])]
# #             coords = tuple(map(int, box.xyxy[0]))
# #             w, h = coords[2]-coords[0], coords[3]-coords[1]

# #             if w*h < MIN_BOX_AREA:
# #                 continue

# #             if label == "person":
# #                 persons.append((coords, int(box.id)))
# #             elif label == "helmet":
# #                 helmets.append(coords)
# #             elif label in ["vest", "ppe"]:
# #                 vests.append(coords)

# #     for p_box, pid in persons:
# #         px1, py1, px2, py2 = p_box
# #         ph = py2 - py1
# #         pcx, pcy = center(p_box)

# #         # Head & body regions
# #         helmet_region = (px1 + int(0.05*(px2-px1)), py1, px2 - int(0.05*(px2-px1)), py1 + int(0.25*ph))
# #         vest_region = (px1 + int(0.05*(px2-px1)), py1 + int(0.45*ph), px2 - int(0.05*(px2-px1)), py1 + int(0.8*ph))

# #         # ---- Helmet detection ----
# #         helmet_detected = any(
# #             iou(h, helmet_region) > 0.2 and math.dist(center(h), center(helmet_region)) < 0.5*ph
# #             for h in helmets if (h[2]-h[0])*(h[3]-h[1]) >= 0.01*ph*ph
# #         )

# #         # ---- Vest detection ----
# #         vest_detected = any(
# #             iou(v, vest_region) > 0.2 and math.dist(center(v), center(vest_region)) < 0.5*ph
# #             for v in vests if (v[2]-v[0])*(v[3]-v[1]) >= 0.03*ph*ph
# #         )

# #         # Update history for smoothing
# #         helmet_history[pid].append(helmet_detected)
# #         vest_history[pid].append(vest_detected)

# #         # Determine if PPE is missing after smoothing
# #         helmet_missing = helmet_history[pid].count(False) >= (SMOOTH_FRAMES // 2)
# #         vest_missing = vest_history[pid].count(False) >= (SMOOTH_FRAMES // 2)

# #         # Update alert counters
# #         helmet_seen[pid] = helmet_seen[pid] + 1 if helmet_missing else 0
# #         vest_seen[pid] = vest_seen[pid] + 1 if vest_missing else 0

# #         # Prepare alert text
# #         missing_items = []
# #         if helmet_seen[pid] > ALERT_AFTER:
# #             missing_items.append("Helmet")
# #         if vest_seen[pid] > ALERT_AFTER:
# #             missing_items.append("Vest")

# #         color = (0, 255, 0) if not missing_items else (0, 0, 255)
# #         text = "PPE OK" if not missing_items else "Missing: " + ", ".join(missing_items)

# #         # Draw person box + text
# #         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
# #         cv2.putText(frame, text, (px1, py1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# #     # Show frame
# #     cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
# #     if cv2.waitKey(1) & 0xFF == ord("q"):
# #         break

# # cap.release()
# # cv2.destroyAllWindows()
# from ultralytics import YOLO
# import cv2
# from collections import defaultdict, deque
# import math

# # -----------------------------
# # Load YOLO PPE model
# # -----------------------------
# model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
# print("Model classes:", model.names)

# # -----------------------------
# # Video capture
# # -----------------------------
# cap = cv2.VideoCapture(0)

# # -----------------------------
# # Settings
# # -----------------------------
# ALERT_AFTER = 45          # Frames (~1.5s at 30 FPS) before alert
# SMOOTH_FRAMES = 5         # Number of frames for smoothing detection
# MIN_BOX_AREA = 400        # Ignore tiny detections

# # -----------------------------
# # PPE tracking
# # -----------------------------
# helmet_seen = defaultdict(int)
# vest_seen = defaultdict(int)

# helmet_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))
# vest_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))

# # -----------------------------
# # Utility functions
# # -----------------------------
# def iou(boxA, boxB):
#     xA = max(boxA[0], boxB[0])
#     yA = max(boxA[1], boxB[1])
#     xB = min(boxA[2], boxB[2])
#     yB = min(boxA[3], boxB[3])
#     interArea = max(0, xB - xA) * max(0, yB - yA)
#     if interArea == 0:
#         return 0.0
#     boxAArea = (boxA[2]-boxA[0])*(boxA[3]-boxA[1])
#     boxBArea = (boxB[2]-boxB[0])*(boxB[3]-boxB[1])
#     return interArea / float(boxAArea + boxBArea - interArea)

# def center(box):
#     x1, y1, x2, y2 = box
#     return ((x1+x2)//2, (y1+y2)//2)

# # -----------------------------
# # Main loop
# # -----------------------------
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     # Run YOLO tracking with lower confidence for small objects
#     results = model.track(frame, conf=0.35)[0]

#     persons, helmets, vests = [], [], []

#     if results.boxes is not None:
#         for box in results.boxes:
#             label = model.names[int(box.cls[0])]
#             coords = tuple(map(int, box.xyxy[0]))
#             w, h = coords[2]-coords[0], coords[3]-coords[1]

#             if w*h < MIN_BOX_AREA:
#                 continue

#             if label == "person":
#                 persons.append((coords, int(box.id)))
#             elif label == "helmet":
#                 helmets.append(coords)
#             elif label in ["vest", "ppe"]:
#                 vests.append(coords)

#     for p_box, pid in persons:
#         px1, py1, px2, py2 = p_box
#         ph = py2 - py1

#         # Define head/body regions
#         helmet_region = (px1 + int(0.05*(px2-px1)), py1, px2 - int(0.05*(px2-px1)), py1 + int(0.25*ph))
#         vest_region = (px1 + int(0.05*(px2-px1)), py1 + int(0.45*ph), px2 - int(0.05*(px2-px1)), py1 + int(0.8*ph))

#         # ---- Helmet detection ----
#         helmet_detected = any(
#             iou(h, helmet_region) > 0.15 and math.dist(center(h), center(helmet_region)) < 0.6*ph
#             for h in helmets if (h[2]-h[0])*(h[3]-h[1]) >= 0.01*ph*ph
#         )

#         # ---- Vest detection ----
#         vest_detected = any(
#             iou(v, vest_region) > 0.15 and math.dist(center(v), center(vest_region)) < 0.6*ph
#             for v in vests if (v[2]-v[0])*(v[3]-v[1]) >= 0.02*ph*ph
#         )

#         # Update smoothing history
#         helmet_history[pid].append(helmet_detected)
#         vest_history[pid].append(vest_detected)

#         # Determine missing status after smoothing
#         helmet_missing = helmet_history[pid].count(False) >= (SMOOTH_FRAMES // 2)
#         vest_missing = vest_history[pid].count(False) >= (SMOOTH_FRAMES // 2)

#         # Update counters
#         helmet_seen[pid] = helmet_seen[pid]+1 if helmet_missing else 0
#         vest_seen[pid] = vest_seen[pid]+1 if vest_missing else 0

#         # Final alert check
#         missing_items = []
#         if helmet_seen[pid] > ALERT_AFTER:
#             missing_items.append("Helmet")
#         if vest_seen[pid] > ALERT_AFTER:
#             missing_items.append("Vest")

#         color = (0, 255, 0) if not missing_items else (0, 0, 255)
#         text = "PPE OK" if not missing_items else "Missing: " + ", ".join(missing_items)

#         # Draw bounding box + alert text
#         cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
#         cv2.putText(frame, text, (px1, py1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

#     cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# cap.release()
# cv2.destroyAllWindows()
from ultralytics import YOLO
import cv2
from collections import defaultdict, deque
import math

# -----------------------------
# Load YOLO PPE model
# -----------------------------
model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\ppe_model.pt")
print("Model classes:", model.names)

# -----------------------------
# Video capture
# -----------------------------
cap = cv2.VideoCapture(0)

# -----------------------------
# Settings
# -----------------------------
ALERT_AFTER = 45          # Frames (~1.5s at 30 FPS) before alert
SMOOTH_FRAMES = 5         # Frames for smoothing
MIN_BOX_AREA = 400        # Ignore tiny detections

# -----------------------------
# PPE tracking
# -----------------------------
helmet_seen = defaultdict(int)
vest_seen = defaultdict(int)

helmet_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))
vest_history = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))

# -----------------------------
# Utility functions
# -----------------------------
def iou(boxA, boxB):
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])
    interArea = max(0, xB - xA) * max(0, yB - yA)
    if interArea == 0:
        return 0.0
    boxAArea = (boxA[2]-boxA[0])*(boxA[3]-boxA[1])
    boxBArea = (boxB[2]-boxB[0])*(boxB[3]-boxB[1])
    return interArea / float(boxAArea + boxBArea - interArea)

def center(box):
    x1, y1, x2, y2 = box
    return ((x1+x2)//2, (y1+y2)//2)

# -----------------------------
# Main loop
# -----------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO tracking (lower confidence to detect small PPE)
    results = model.track(frame, conf=0.35)[0]

    persons, helmets, vests = [], [], []

    if results.boxes is not None:
        for box in results.boxes:
            label = model.names[int(box.cls[0])]
            coords = tuple(map(int, box.xyxy[0]))
            w, h = coords[2]-coords[0], coords[3]-coords[1]

            if w*h < MIN_BOX_AREA:
                continue

            if label == "person":
                persons.append((coords, int(box.id)))
            elif label == "helmet":
                helmets.append(coords)
            elif label in ["vest", "ppe"]:
                vests.append(coords)

    for p_box, pid in persons:
        px1, py1, px2, py2 = p_box
        ph = py2 - py1

        # ---- Dynamic PPE check ----
        helmet_detected = any(
            iou(h, p_box) > 0.05 and h[1] < py1 + ph*0.35  # helmet in top 35% of person box
            for h in helmets
        )

        vest_detected = any(
            iou(v, p_box) > 0.05 and v[1] > py1 + ph*0.3 and v[3] < py2  # vest in middle-bottom of person
            for v in vests
        )

        # ---- Update history for smoothing ----
        helmet_history[pid].append(helmet_detected)
        vest_history[pid].append(vest_detected)

        # ---- Determine missing after smoothing ----
        helmet_missing = helmet_history[pid].count(False) >= (SMOOTH_FRAMES // 2)
        vest_missing = vest_history[pid].count(False) >= (SMOOTH_FRAMES // 2)

        # ---- Update counters ----
        helmet_seen[pid] = helmet_seen[pid]+1 if helmet_missing else 0
        vest_seen[pid] = vest_seen[pid]+1 if vest_missing else 0

        # ---- Alert check ----
        missing_items = []
        if helmet_seen[pid] > ALERT_AFTER:
            missing_items.append("Helmet")
        if vest_seen[pid] > ALERT_AFTER:
            missing_items.append("Vest")

        color = (0, 255, 0) if not missing_items else (0, 0, 255)
        text = "PPE OK" if not missing_items else "Missing: " + ", ".join(missing_items)

        # ---- Draw person box + text ----
        cv2.rectangle(frame, (px1, py1), (px2, py2), color, 3)
        cv2.putText(frame, text, (px1, py1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    # ---- Display frame ----
    cv2.imshow("CCTV PPE Detection", cv2.resize(frame, (960, 540)))
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
