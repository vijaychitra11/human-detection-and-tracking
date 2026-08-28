# Human Detection and Tracking using YOLOv8 and Deep SORT

This project performs real-time human detection and multi-object tracking from video using **YOLOv8**, **Deep SORT**, and **OpenCV**.

YOLOv8 detects people in each video frame, while Deep SORT assigns a unique tracking ID to each detected person and helps maintain that ID across consecutive frames.

## Features

- 👤 Human detection using YOLOv8
- 🎯 Detects only the `person` class
- 🆔 Unique tracking ID for each person
- 🔄 Multi-object tracking using Deep SORT
- 🎥 Supports video input
- 📹 Real-time detection visualization
- 💾 Can be extended to save output videos

## Project Architecture

```text
Input Video
     │
     ▼
OpenCV Frame Extraction
     │
     ▼
YOLOv8 Person Detection
     │
     ▼
Bounding Boxes + Confidence
     │
     ▼
Deep SORT Tracker
     │
     ▼
Unique Person IDs
     │
     ▼
Tracked Video Output
```

## Project Structure

```text
human_detection_tracking/
│
├── main.py
├── README.md
├── .gitignore
├── requirements.txt
│
├── input/
│   └── sample.mp4
│
├── output/
│
└── .venv/
```

## Technologies Used

- Python
- YOLOv8
- Deep SORT
- OpenCV

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/vijaychitra11/yolov8-deepsort-human-tracking.git
```

Move into the project folder:

```bash
cd yolov8-deepsort-human-tracking
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install ultralytics opencv-python deep-sort-realtime setuptools
```

## Input Video

Place your input video inside the `input` folder.

Example:

```text
input/sample.mp4
```

Make sure the video filename matches the path used in `main.py`.

Example:

```python
VIDEO_PATH = "input/sample.mp4"
```

## Run the Project

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run:

```powershell
python main.py
```

Press:

```text
Q
```

to stop the program.

## How It Works

### YOLOv8 Human Detection

YOLOv8 processes each frame and detects the `person` class.

In the COCO dataset:

```text
Person Class ID = 0
```

Example:

```python
results = model(
    frame,
    classes=[0],
    conf=0.5,
    verbose=False
)
```

### Deep SORT Tracking

YOLO detections are passed to Deep SORT.

Deep SORT associates the same person across multiple frames and assigns a unique ID.

Example:

```text
Person → ID: 1
Person → ID: 2
Person → ID: 3
```

As a person moves through the video, the system attempts to maintain the same tracking ID.

## Example Output

```text
+--------------------------------------+
|                                      |
|   ┌────────────────┐                 |
|   │ Person ID: 1   │                 |
|   │                │                 |
|   └────────────────┘                 |
|                                      |
|                 ┌────────────────┐   |
|                 │ Person ID: 2   │   |
|                 │                │   |
|                 └────────────────┘   |
|                                      |
+--------------------------------------+
```

## Future Improvements

- Person counting
- Unique visitor counting
- Entry and exit detection
- Line crossing detection
- Trajectory visualization
- Zone-based monitoring
- CCTV camera support
- RTSP live stream support
- Alert system
- Save tracked output video

## Author

**Vijay Chitra**

GitHub: https://github.com/vijaychitra11

## License

This project is created for learning and research purposes.
