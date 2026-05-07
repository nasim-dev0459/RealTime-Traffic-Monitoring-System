import cv2
import pandas as pd
from ultralytics import YOLO
from tracker import *
import time
import cvzone
import csv
from datetime import datetime

# Load the pre-trained YOLOv8 Nano model
model = YOLO('yolov8n.pt')

# Open the video file
cap = cv2.VideoCapture('Highway Traffic.mp4')

# Initialize the custom Tracker class
tracker = Tracker()

# Dictionaries for tracking entrance times and recorded data
vh_entrance_time = {}
vh_completed_speed = {} # To store speed once calculated
recorded_vehicles = set()
total_vehicles_passed = 0

# CSV Setup
csv_file = "traffic_data_final.csv"
with open(csv_file, mode='w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Vehicle ID', 'Type', 'Speed (Km/h)', 'Time Stamp'])

# Constants for multi-line speed calculation
line_1 = 320         # Entry Line (Blue)
line_2 = 400         # Exit Line (Red)
distance = 10        # Actual distance between line_1 and line_2 in meters
speed_limit = 80     # Km/h

# Get class names from the model
class_names = model.names

while True:    
    ret, frame = cap.read()
    if not ret:
        break
        
    frame = cv2.resize(frame, (1020, 500))

    # Perform object detection
    results = model.predict(frame, conf=0.3, verbose=False)
    
    detection_data = results[0].boxes.data
    px = pd.DataFrame(detection_data).astype("float")
    list_of_vehicles = []
             
    for index, row in px.iterrows():
        x1, y1, x2, y2, class_id = int(row[0]), int(row[1]), int(row[2]), int(row[3]), int(row[5])
        
        # Class Filtering: 2:car, 5:bus, 7:truck
        if class_id in [2, 5, 7]: 
            list_of_vehicles.append([x1, y1, x2, y2, class_id])
            
    # Update tracker with class info
    # (Note: Modified to keep class_id reference)
    rects_only = [v[:4] for v in list_of_vehicles]
    tracked_boxes = tracker.update(rects_only)
    
    for bbox in tracked_boxes:
        x3, y3, x4, y4, vehicle_id = bbox
        cx = int(x3 + x4) // 2
        cy = int(y3 + y4) // 2
        
        # Identify the class of the current vehicle
        v_type = "Vehicle"
        for v in list_of_vehicles:
            vx1, vy1, vx2, vy2, v_cid = v
            if abs(x3-vx1)<10 and abs(y3-vy1)<10: # Matching current box with detection
                v_type = class_names[v_cid].capitalize()
                break

        # Step 1: Vehicle hits Entry Line (Line 1)
        if line_1 < (cy + 5) and line_1 > (cy - 5):
            vh_entrance_time[vehicle_id] = time.time()
            
        # Step 2: Vehicle hits Exit Line (Line 2)
        if line_2 < (cy + 5) and line_2 > (cy - 5):
            if vehicle_id in vh_entrance_time:
                time_diff = time.time() - vh_entrance_time[vehicle_id]
                
                if time_diff > 0:
                    speed_ms = distance / time_diff
                    speed_kh = int(speed_ms * 3.6)
                    vh_completed_speed[vehicle_id] = speed_kh

                    # Step 3: Log to CSV (Only once per vehicle)
                    if vehicle_id not in recorded_vehicles:
                        total_vehicles_passed += 1
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        with open(csv_file, mode='a', newline='') as f:
                            writer = csv.writer(f)
                            writer.writerow([vehicle_id, v_type, speed_kh, timestamp])
                        recorded_vehicles.add(vehicle_id)

        # Visual Feedback
        current_speed = vh_completed_speed.get(vehicle_id, 0)
        rect_color = (0, 0, 255) if current_speed > speed_limit else (0, 255, 0)
        
        # Drawing Box & Info
        cvzone.cornerRect(frame, (x3, y3, x4 - x3, y4 - y3), l=15, t=3, rt=1, 
                          colorR=rect_color, colorC=(0, 255, 255))
        
        display_text = f"{v_type} #{vehicle_id}"
        if current_speed > 0:
            display_text += f" | {current_speed} Km/h"
            
        cvzone.putTextRect(frame, display_text, (x3, y3 - 10), scale=0.8, thickness=1, 
                           colorR=rect_color, colorT=(255, 255, 255), offset=5)

    # UI: Counter and Multi-Lines
    cvzone.putTextRect(frame, f"Total Count: {total_vehicles_passed}", (50, 50), 
                       scale=1.5, thickness=2, colorR=(255, 0, 0), offset=10)
    
    # Entry Line (Blue) and Exit Line (Red)
    cv2.line(frame, (100, line_1), (900, line_1), (255, 0, 0), 2)
    cv2.putText(frame, "Entry Line", (100, line_1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
    
    cv2.line(frame, (100, line_2), (900, line_2), (0, 0, 255), 2)
    cv2.putText(frame, "Exit Line", (100, line_2 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

    cv2.imshow("Advanced Vehicle Speed Analysis", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()