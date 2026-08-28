\# Human Detection and Tracking using YOLOv8 and Deep SORT



This project performs real-time human detection and multi-object tracking using \*\*YOLOv8\*\*, \*\*Deep SORT\*\*, and \*\*OpenCV\*\*.



The system detects people in a video and assigns a unique ID to each person. Deep SORT helps maintain the same ID as a person moves across multiple video frames.



\## Features



\- Human detection using YOLOv8

\- Detects only the `person` class

\- Multi-object tracking using Deep SORT

\- Unique tracking ID for each person

\- Supports video input

\- Real-time visualization using OpenCV



\## Project Architecture



```text

Input Video

&#x20;    |

&#x20;    v

OpenCV Frame Extraction

&#x20;    |

&#x20;    v

YOLOv8 Person Detection

&#x20;    |

&#x20;    v

Bounding Boxes + Confidence

&#x20;    |

&#x20;    v

Deep SORT Tracker

&#x20;    |

&#x20;    v

Unique Person IDs

&#x20;    |

&#x20;    v

Tracked Video Output

```



\## Project Structure



```text

detect/

│

├── main.py

├── README.md

├── requirements.txt

├── .gitignore

│

├── input/

│   └── sample.mp4

│

└── output/

```



\## Technologies Used



\- Python

\- YOLOv8

\- Deep SORT

\- OpenCV



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/vijaychitra11/yolov8-deepsort-human-tracking.git

cd yolov8-deepsort-human-tracking

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the virtual environment



\#### Windows PowerShell



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\#### Windows Command Prompt



```cmd

.venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\## Input Video



Place your video inside the `input` folder.



Example:



```text

input/sample.mp4

```



Make sure the path in `main.py` matches your video filename:



```python

video\_path = "input/sample.mp4"

```



\## Run the Project



Activate the virtual environment and run:



```bash

python main.py

```



Press:



```text

Q

```



to stop the video.



\## How It Works



\### YOLOv8 Detection



YOLOv8 processes each video frame and detects only humans.



```python

results = model(

&#x20;   frame,

&#x20;   classes=\[0],

&#x20;   conf=0.5,

&#x20;   verbose=False

)

```



`classes=\[0]` represents the `person` class in the COCO dataset.



\### Deep SORT Tracking



YOLO detections are passed to Deep SORT.



Deep SORT associates detections between consecutive frames and assigns a unique tracking ID.



Example:



```text

Person A -> ID 1

Person B -> ID 2

Person C -> ID 3

```



As people move, Deep SORT attempts to maintain the same ID.



\## Example Output



```text

+----------------------------------+

|                                  |

|   +-------------+                |

|   | Person ID: 1|                |

|   |             |                |

|   +-------------+                |

|                                  |

|                +-------------+   |

|                | Person ID: 2|   |

|                |             |   |

|                +-------------+   |

|                                  |

+----------------------------------+

```



\## Future Improvements



\- Save tracked output video

\- Person counting

\- Unique visitor counting

\- Trajectory visualization

\- Line crossing detection

\- Entry and exit counting

\- CCTV camera support

\- RTSP stream support

\- Vehicle detection and tracking



\## Author



Vijay Chitra



\## License



This project is created for learning and research purposes.

