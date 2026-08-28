import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort


# ==========================================
# 1. LOAD YOLO
# ==========================================

model = YOLO("yolov8n.pt")


# ==========================================
# 2. LOAD DEEP SORT
# ==========================================

tracker = DeepSort(
    max_age=30,
    n_init=3
)


# ==========================================
# 3. OPEN VIDEO
# ==========================================

video_path = "input/sample.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("ERROR: Could not open video")
    exit()

print("Video opened successfully!")


# ==========================================
# 4. PROCESS VIDEO
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Video finished.")
        break


    # ======================================
    # YOLO PERSON DETECTION
    # ======================================

    results = model(
        frame,
        classes=[0],
        conf=0.5,
        verbose=False
    )


    # ======================================
    # CREATE DETECTION LIST
    # ======================================

    detections = []


    for result in results:

        for box in result.boxes:

            # Get bounding box
            x1, y1, x2, y2 = (
                box.xyxy[0]
                .cpu()
                .numpy()
            )

            # Confidence
            confidence = float(box.conf[0])


            # Convert:
            #
            # x1,y1,x2,y2
            #
            # to:
            #
            # x,y,width,height

            width = x2 - x1
            height = y2 - y1


            detections.append(
                (
                    [
                        float(x1),
                        float(y1),
                        float(width),
                        float(height)
                    ],
                    confidence,
                    "person"
                )
            )


    # ======================================
    # DEEP SORT TRACKING
    # ======================================

    tracks = tracker.update_tracks(
        detections,
        frame=frame
    )


    # ======================================
    # DRAW TRACKING BOXES
    # ======================================

    for track in tracks:

        # Skip unconfirmed tracks
        if not track.is_confirmed():
            continue

        # Get ID
        track_id = track.track_id

        # Get bounding box
        l, t, r, b = track.to_ltrb()

        l = int(l)
        t = int(t)
        r = int(r)
        b = int(b)


        # Draw rectangle
        cv2.rectangle(
            frame,
            (l, t),
            (r, b),
            (0, 255, 0),
            2
        )


        # Draw ID
        cv2.putText(
            frame,
            f"Person ID: {track_id}",
            (l, max(t - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )


    # ======================================
    # SHOW VIDEO
    # ======================================

    cv2.imshow(
        "YOLOv8 + Deep SORT",
        frame
    )


    # Press Q to stop
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# ==========================================
# CLEANUP
# ==========================================

cap.release()
cv2.destroyAllWindows()

print("Finished!")