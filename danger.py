from ultralytics import YOLO
import cv2
import math
from collections import defaultdict, deque

model = YOLO(r"C:\Users\USER\Desktop\construction_safetysite\yolov8m.pt")
cap = cv2.VideoCapture(0)

# --------------------
DANGER_RADIUS = 240
MOTION_THRESH = 6
SMOOTH = 5
ALERT_FRAMES = 10
# --------------------

prev_machine_pos = {}
size_history = deque(maxlen=20)
danger_hist = defaultdict(lambda: deque(maxlen=SMOOTH))
danger_count = defaultdict(int)

def center(b):
    return ((b[0]+b[2])//2, (b[1]+b[3])//2)

def distance(a,b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

while True:
    ret, frame = cap.read()
    if not ret:
        break

    res = model.track(frame, persist=True, conf=0.4)[0]

    persons, machines = [], []

    if res.boxes:
        for i,b in enumerate(res.boxes):
            cls = model.names[int(b.cls[0])]
            x1,y1,x2,y2 = map(int,b.xyxy[0])
            obj_id = int(b.id[0]) if b.id else i

            if cls=="person":
                persons.append((x1,y1,x2,y2,obj_id))
            elif cls in ["truck","excavator","crane","loader","machine"]:
                machines.append((x1,y1,x2,y2,obj_id))

    # ---- Machine movement
    moving_centers = []

    for m in machines:
        x1,y1,x2,y2,mid = m
        mc = center((x1,y1,x2,y2))
        prev = prev_machine_pos.get(mid, mc)
        prev_machine_pos[mid] = mc

        if distance(mc, prev) > MOTION_THRESH:
            moving_centers.append(mc)

        cv2.rectangle(frame,(x1,y1),(x2,y2),(255,255,0),2)

    # ---- Collect average adult height
    for p in persons:
        h = p[3]-p[1]
        size_history.append(h)

    avg_adult_height = sum(size_history)/len(size_history) if size_history else 1

    # ---- Person / Child logic
    for px1,py1,px2,py2,pid in persons:
        pc = center((px1,py1,px2,py2))
        ph = py2-py1

        is_child = ph < 0.6 * avg_adult_height

        danger_now = False
        for mc in moving_centers:
            if distance(pc, mc) < DANGER_RADIUS:
                danger_now = True
                break

        danger_hist[pid].append(danger_now)
        danger_count[pid] = danger_count[pid]+1 if danger_hist[pid].count(True)>SMOOTH//2 else 0

        # ---- Visualization
        if danger_count[pid] > ALERT_FRAMES:
            color = (0,0,255)
            label = "CHILD IN DANGER" if is_child else "PERSON IN DANGER"
        else:
            color = (0,255,0)
            label = "CHILD" if is_child else "PERSON"

        cv2.rectangle(frame,(px1,py1),(px2,py2),color,3)
        cv2.putText(frame,label,(px1,py1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,color,2)

    cv2.imshow("Child & Person Danger Detection", cv2.resize(frame,(960,540)))
    if cv2.waitKey(1) & 0xFF in [27, ord('q')]:
        break

cap.release()
cv2.destroyAllWindows()
