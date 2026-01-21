
# from ultralytics import YOLO
# import cv2
# import math
# from collections import defaultdict, deque

# # -----------------------------
# # Load YOLO
# # -----------------------------
# model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8m.pt")
# print("Classes:", model.names)

# # -----------------------------
# # Camera
# # -----------------------------
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("Camera error")
#     exit()

# # -----------------------------
# # Parameters
# # -----------------------------
# ALERT_AFTER = 20
# SMOOTH_FRAMES = 5
# MIN_BOX_AREA = 500

# NEAR_DISTANCE = 180        # person near machine
# MOTION_THRESHOLD = 8       # pixels (movement)

# # -----------------------------
# # Tracking buffers
# # -----------------------------
# helmet_hist = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))
# vest_hist = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))

# helmet_cnt = defaultdict(int)
# vest_cnt = defaultdict(int)

# danger_hist = defaultdict(lambda: deque(maxlen=SMOOTH_FRAMES))
# danger_cnt = defaultdict(int)

# # Store previous machine positions
# prev_machine_centers = {}

# # -----------------------------
# # Utility functions
# # -----------------------------
# def center(box):
#     x1,y1,x2,y2 = box
#     return ((x1+x2)//2, (y1+y2)//2)

# def distance(a, b):
#     ax,ay = a
#     bx,by = b
#     return math.sqrt((ax-bx)**2 + (ay-by)**2)

# def iou(a, b):
#     xA = max(a[0], b[0])
#     yA = max(a[1], b[1])
#     xB = min(a[2], b[2])
#     yB = min(a[3], b[3])
#     inter = max(0, xB-xA) * max(0, yB-yA)
#     if inter == 0:
#         return 0
#     areaA = (a[2]-a[0])*(a[3]-a[1])
#     areaB = (b[2]-b[0])*(b[3]-b[1])
#     return inter / (areaA + areaB - inter)

# # -----------------------------
# # Main loop
# # -----------------------------
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model.track(frame, persist=True, conf=0.35)[0]

#     persons, helmets, vests = [], [], []
#     machines = []

#     # -----------------------------
#     # Parse detections
#     # -----------------------------
#     if results.boxes is not None:
#         for i, box in enumerate(results.boxes):
#             label = model.names[int(box.cls[0])]
#             x1,y1,x2,y2 = map(int, box.xyxy[0])

#             if (x2-x1)*(y2-y1) < MIN_BOX_AREA:
#                 continue

#             obj_id = int(box.id[0]) if box.id is not None else i
#             coords = (x1,y1,x2,y2)

#             if label == "person":
#                 persons.append((coords, obj_id))
#             elif label == "helmet":
#                 helmets.append(coords)
#             elif label in ["vest", "ppe"]:
#                 vests.append(coords)
#             elif label in ["truck", "crane", "machine", "excavator", "loader"]:
#                 machines.append((coords, obj_id))

#             cv2.rectangle(frame,(x1,y1),(x2,y2),(255,255,0),2)
#             cv2.putText(frame,label,(x1,y1-5),
#                         cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,0),2)

#     # -----------------------------
#     # Process each person
#     # -----------------------------
#     for p_box, pid in persons:
#         px1,py1,px2,py2 = p_box
#         ph = py2 - py1

#         helmet_ok = any(iou(h,p_box)>0.2 and h[1]<py1+ph*0.35 for h in helmets)
#         vest_ok = any(iou(v,p_box)>0.2 and py1+ph*0.3<v[1]<py2 for v in vests)

#         helmet_hist[pid].append(helmet_ok)
#         vest_hist[pid].append(vest_ok)

#         helmet_cnt[pid] = helmet_cnt[pid]+1 if helmet_hist[pid].count(False)>=SMOOTH_FRAMES//2 else 0
#         vest_cnt[pid] = vest_cnt[pid]+1 if vest_hist[pid].count(False)>=SMOOTH_FRAMES//2 else 0

#         # -----------------------------
#         # MOTION-BASED MACHINE CHECK
#         # -----------------------------
#         danger_now = False
#         pc = center(p_box)

#         for m_box, mid in machines:
#             mc = center(m_box)

#             prev = prev_machine_centers.get(mid, mc)
#             movement = distance(mc, prev)

#             machine_moving = movement > MOTION_THRESHOLD
#             prev_machine_centers[mid] = mc

#             if machine_moving and distance(pc, mc) < NEAR_DISTANCE:
#                 danger_now = True
#                 cv2.line(frame, pc, mc, (0,0,255), 2)

#             status = "MOVING" if machine_moving else "IDLE"
#             cv2.putText(frame, status, (m_box[0], m_box[1]-20),
#                         cv2.FONT_HERSHEY_SIMPLEX,0.6,
#                         (0,0,255) if machine_moving else (0,255,0),2)

#         danger_hist[pid].append(danger_now)
#         danger_cnt[pid] = danger_cnt[pid]+1 if danger_hist[pid].count(True)>=SMOOTH_FRAMES//2 else 0

#         # -----------------------------
#         # Final alert decision
#         # -----------------------------
#         alerts = []
#         if helmet_cnt[pid] > ALERT_AFTER:
#             alerts.append("Helmet Missing")
#         if vest_cnt[pid] > ALERT_AFTER:
#             alerts.append("Vest Missing")
#         if danger_cnt[pid] > ALERT_AFTER:
#             alerts.append("Near Moving Machine")

#         if alerts:
#             color = (0,0,255)
#             text = "ALERT: " + ", ".join(alerts)
#         else:
#             color = (0,255,0)
#             text = "SAFE"

#         cv2.rectangle(frame,(px1,py1),(px2,py2),color,3)
#         cv2.putText(frame,text,(px1,py1-10),
#                     cv2.FONT_HERSHEY_SIMPLEX,0.7,color,2)

#     cv2.imshow("Motion-Based Construction Safety", cv2.resize(frame,(960,540)))

#     if cv2.waitKey(1) & 0xFF in [27, ord('q')]:
#         break

# cap.release()
# cv2.destroyAllWindows()
# print("Stopped safely")
from ultralytics import YOLO
import cv2
import math
from collections import defaultdict, deque

# -----------------------------
# Load model
# -----------------------------
model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8m.pt")
print("Classes:", model.names)

cap = cv2.VideoCapture(0)

# -----------------------------
# Parameters
# -----------------------------
NEAR_DISTANCE = 220
MOTION_THRESHOLD = 6
ALERT_AFTER = 15
SMOOTH = 5

helmet_hist = defaultdict(lambda: deque(maxlen=SMOOTH))
vest_hist = defaultdict(lambda: deque(maxlen=SMOOTH))
danger_hist = defaultdict(lambda: deque(maxlen=SMOOTH))

helmet_cnt = defaultdict(int)
vest_cnt = defaultdict(int)
danger_cnt = defaultdict(int)

prev_machine_center = {}

# -----------------------------
# Utils
# -----------------------------
def center(box):
    x1,y1,x2,y2 = box
    return ((x1+x2)//2, (y1+y2)//2)

def dist(a,b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

# -----------------------------
# Loop
# -----------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    res = model.track(frame, persist=True, conf=0.4)[0]

    persons, helmets, vests, machines = [], [], [], []

    if res.boxes:
        for i, b in enumerate(res.boxes):
            cls = model.names[int(b.cls[0])]
            x1,y1,x2,y2 = map(int, b.xyxy[0])
            obj_id = int(b.id[0]) if b.id is not None else i

            if cls == "person":
                persons.append((x1,y1,x2,y2,obj_id))
            elif cls == "helmet":
                helmets.append((x1,y1,x2,y2))
            elif cls in ["vest","ppe"]:
                vests.append((x1,y1,x2,y2))
            elif cls in ["truck","crane","excavator","loader","machine"]:
                machines.append((x1,y1,x2,y2,obj_id))

    # -----------------------------
    # Check machine movement
    # -----------------------------
    moving_machines = []

    for m in machines:
        mx1,my1,mx2,my2,mid = m
        mc = center((mx1,my1,mx2,my2))
        prev = prev_machine_center.get(mid, mc)
        move = dist(mc, prev)
        prev_machine_center[mid] = mc

        if move > MOTION_THRESHOLD:
            moving_machines.append(mc)

        cv2.putText(frame,
            "MOVING" if move>MOTION_THRESHOLD else "IDLE",
            (mx1,my1-10),
            cv2.FONT_HERSHEY_SIMPLEX,0.6,
            (0,0,255) if move>MOTION_THRESHOLD else (0,255,0),2)

    # -----------------------------
    # Process persons
    # -----------------------------
    for px1,py1,px2,py2,pid in persons:
        pw, ph = px2-px1, py2-py1
        pc = center((px1,py1,px2,py2))

        # ---- HELMET LOGIC (HEAD ZONE)
        helmet_ok = False
        head_y_limit = py1 + int(0.35*ph)

        for h in helmets:
            hc = center(h)
            if px1 < hc[0] < px2 and py1 < hc[1] < head_y_limit:
                helmet_ok = True
                break

        # ---- VEST LOGIC (TORSO ZONE)
        vest_ok = False
        torso_top = py1 + int(0.35*ph)
        torso_bot = py1 + int(0.75*ph)

        for v in vests:
            vc = center(v)
            if px1 < vc[0] < px2 and torso_top < vc[1] < torso_bot:
                vest_ok = True
                break

        helmet_hist[pid].append(helmet_ok)
        vest_hist[pid].append(vest_ok)

        helmet_cnt[pid] = helmet_cnt[pid]+1 if helmet_hist[pid].count(False)>SMOOTH//2 else 0
        vest_cnt[pid] = vest_cnt[pid]+1 if vest_hist[pid].count(False)>SMOOTH//2 else 0

        # ---- DANGER ZONE LOGIC (ALL PERSONS)
        danger_now = False
        for mc in moving_machines:
            if dist(pc, mc) < NEAR_DISTANCE:
                danger_now = True
                break

        danger_hist[pid].append(danger_now)
        danger_cnt[pid] = danger_cnt[pid]+1 if danger_hist[pid].count(True)>SMOOTH//2 else 0

        # -----------------------------
        # FINAL STATUS
        # -----------------------------
        alerts = []
        if helmet_cnt[pid] > ALERT_AFTER:
            alerts.append("Helmet Missing")
        if vest_cnt[pid] > ALERT_AFTER:
            alerts.append("Vest Missing")
        if danger_cnt[pid] > ALERT_AFTER:
            alerts.append("Near Moving Machine")

        if alerts:
            color = (0,0,255)
            label = "ALERT: " + ", ".join(alerts)
        else:
            color = (0,255,0)
            label = "SAFE"

        cv2.rectangle(frame,(px1,py1),(px2,py2),color,3)
        cv2.putText(frame,label,(px1,py1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,color,2)

    cv2.imshow("Construction Safety System", cv2.resize(frame,(960,540)))
    if cv2.waitKey(1) & 0xFF in [27, ord('q')]:
        break

cap.release()
cv2.destroyAllWindows()
