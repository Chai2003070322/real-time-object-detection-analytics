# 🎯 Real-Time Object Detection and Analytics System

An end-to-end **Real-Time Object Detection and Analytics System** developed using **Python, YOLOv3, OpenCV, SQLite, Pandas, and Streamlit**.

The application detects and counts multiple objects from a live webcam feed using the YOLOv3 object detection model. Detection observations are periodically stored in an SQLite database with timestamps and visualized through an interactive Streamlit analytics dashboard.

---

## 📌 Project Overview

Traditional object detection applications often display detected objects only in real time without storing the results for later analysis.

This project extends real-time object detection by integrating a database and analytics dashboard.

The system performs the following operations:

1. Captures live video using a webcam.
2. Processes video frames using OpenCV.
3. Detects objects using the YOLOv3 model.
4. Applies Non-Maximum Suppression to reduce overlapping detections.
5. Counts the detected objects in each processed frame.
6. Stores detection observations periodically in an SQLite database.
7. Records the object name, object count, and detection timestamp.
8. Retrieves stored detection data using SQL.
9. Visualizes historical detection data using a Streamlit dashboard.

---

## ✨ Features

- Real-time object detection using YOLOv3
- Live webcam video processing
- Detection of multiple object classes
- Object counting
- Confidence-based detection filtering
- Non-Maximum Suppression (NMS)
- SQLite database integration
- Timestamp-based detection storage
- Periodic database storage to reduce excessive duplicate records
- Interactive Streamlit analytics dashboard
- Object-based data filtering
- Detection history visualization
- Detection timeline analysis
- Top detected object analysis
- Raw database record visualization
- CSV data export support
- Modular Python project structure

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and webcam integration |
| YOLOv3 | Real-time object detection |
| NumPy | Numerical and array operations |
| SQLite | Detection data storage |
| SQL | Database creation, insertion, and retrieval |
| Pandas | Data processing and analysis |
| Streamlit | Interactive analytics dashboard |

---

## 🏗️ System Architecture

```text
                Live Webcam
                     │
                     ▼
               OpenCV Capture
                     │
                     ▼
              YOLOv3 Detection
                     │
                     ▼
         Confidence Score Filtering
                     │
                     ▼
       Non-Maximum Suppression (NMS)
                     │
                     ▼
              Object Counting
                     │
                     ▼
            SQLite Database
                     │
                     ▼
              SQL Data Query
                     │
                     ▼
             Pandas Processing
                     │
                     ▼
          Streamlit Dashboard
```

---

## 📂 Project Structure

```text
real-time-object-detection-analytics/
│
├── camera.py
│   └── Handles webcam input, YOLO detection, object counting,
│       and sends detection data to the database.
│
├── database.py
│   └── Creates the SQLite database and stores detection records.
│
├── dashboard.py
│   └── Retrieves stored data and displays analytics using Streamlit.
│
├── coco.names
│   └── Contains the COCO dataset object class names.
│
├── yolov3.cfg
│   └── YOLOv3 model configuration file.
│
├── requirements.txt
│   └── Python dependencies required to run the project.
│
├── README.md
│   └── Project documentation.
│
├── .gitignore
│   └── Specifies files that should not be uploaded to GitHub.
│
└── screenshots/
    ├── object_detection.png
    └── dashboard.png
```

The `yolov3.weights` model file is not included in the repository because of its large file size.

---

# 🚀 Installation and Setup

## 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd real-time-object-detection-analytics
```

---

## 2. Install Required Python Packages

Make sure Python is installed on your system.

Install all required dependencies using:

```bash
pip install -r requirements.txt
```

Alternatively, install the packages manually:

```bash
pip install opencv-python numpy pandas streamlit
```

SQLite support is included with standard Python installations, so it normally does not require separate installation.

---

## 3. Download YOLOv3 Model Files

The project requires the following YOLOv3 files:

```text
yolov3.weights
yolov3.cfg
coco.names
```

Place all three files inside the main project directory.

The `yolov3.weights` file is excluded from this repository because of its large size.

You can obtain the official YOLO resources from the Darknet project website.

After downloading, your project directory should contain:

```text
camera.py
database.py
dashboard.py
yolov3.weights
yolov3.cfg
coco.names
```

---

# ▶️ Running the Application

## Step 1: Run the Object Detection System

Open a terminal in the project directory and run:

```bash
python camera.py
```

The webcam window will open and the YOLOv3 model will start detecting objects in real time.

The application will:

- Detect objects from the webcam feed.
- Display bounding boxes around detected objects.
- Display detected object labels.
- Count objects by category.
- Store detection observations in the SQLite database periodically.

Press the **ESC key** to stop the object detection application.

---

## Step 2: Run the Streamlit Dashboard

Open another terminal in the same project directory and run:

```bash
streamlit run dashboard.py
```

If the `streamlit` command is not recognized, run:

```bash
python -m streamlit run dashboard.py
```

The dashboard will automatically open in your default web browser.

---

# 📊 Analytics Dashboard

The Streamlit dashboard provides an interactive interface for analyzing stored object detection data.

The dashboard includes:

- Total detection observations
- Number of unique detected object categories
- Number of database records
- Object-based filtering
- Object detection summary
- Detection timeline
- Top detected objects
- Historical detection records
- CSV data export

---

## 📸 Screenshots

### Real-Time Object Detection

![Real-Time Object Detection](screenshots/object_detection.png)

### Analytics Dashboard

![Streamlit Analytics Dashboard](screenshots/dashboard.png)

---

# 🗄️ Database Design

The project uses an SQLite database named:

```text
object_detection.db
```

The database contains a `detections` table.

### Table Structure

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique record ID |
| object_name | TEXT | Name of the detected object |
| object_count | INTEGER | Number of objects detected in the observation |
| detected_at | DATETIME | Date and time of detection |

The database is automatically created when the object detection application is started for the first time.

---

## Example Detection Records

| ID | Object Name | Object Count | Detected At |
|---|---|---|---|
| 1 | person | 2 | 2026-07-18 10:30:05 |
| 2 | chair | 1 | 2026-07-18 10:30:05 |
| 3 | bottle | 1 | 2026-07-18 10:30:10 |

---

# 🔍 How Object Detection Works

The application captures frames from the webcam using OpenCV.

Each frame is converted into a blob and passed to the YOLOv3 neural network.

YOLO predicts:

- Object class
- Bounding box coordinates
- Confidence score

Only detections above the configured confidence threshold are considered.

Non-Maximum Suppression is then applied to remove overlapping bounding boxes representing the same object.

The final detected objects are counted and displayed on the video frame.

Detection observations are periodically sent to the SQLite database for historical analysis.

---

# 💾 Database Storage Strategy

A webcam application can process many frames every second. Saving detection results from every frame would create a large number of repetitive database records.

To reduce unnecessary database writes, this project stores detection observations at predefined time intervals.

This provides a balance between:

- Real-time object detection
- Historical detection analysis
- Database storage efficiency

> **Note:** The stored counts represent periodic detection observations rather than globally unique physical objects. The same physical object may be observed in multiple storage intervals.

Unique object tracking can be implemented in a future version using tracking algorithms such as ByteTrack or DeepSORT.

---

# 📈 Example SQL Analysis

The stored data can also be analyzed directly using SQL.

### View All Detection Records

```sql
SELECT *
FROM detections;
```

### Total Observations by Object

```sql
SELECT
    object_name,
    SUM(object_count) AS total_observations
FROM detections
GROUP BY object_name
ORDER BY total_observations DESC;
```

### Most Frequently Observed Object Categories

```sql
SELECT
    object_name,
    SUM(object_count) AS total_observations
FROM detections
GROUP BY object_name
ORDER BY total_observations DESC
LIMIT 5;
```

### Maximum Simultaneous Count by Object

```sql
SELECT
    object_name,
    MAX(object_count) AS maximum_count
FROM detections
GROUP BY object_name;
```

---

# 🧩 Project Modules

## `camera.py`

Responsible for:

- Accessing the webcam
- Processing video frames
- Running YOLOv3 inference
- Applying confidence filtering
- Applying Non-Maximum Suppression
- Drawing bounding boxes
- Displaying object labels
- Counting detected objects
- Sending detection observations to the database

## `database.py`

Responsible for:

- Connecting to SQLite
- Creating the database
- Creating the detections table
- Inserting detection records
- Managing database connections

## `dashboard.py`

Responsible for:

- Connecting to the SQLite database
- Retrieving detection records using SQL
- Processing data using Pandas
- Displaying dashboard metrics
- Filtering detection data
- Generating interactive visualizations
- Displaying historical records

---

# ⚠️ Current Limitations

- The application currently uses YOLOv3, which is older than newer YOLO architectures.
- Detection accuracy depends on lighting, camera quality, and model confidence.
- The same physical object may be counted across multiple observation intervals.
- The application currently uses a local SQLite database.
- The application requires the YOLO model files to be downloaded separately.

---

# 🔮 Future Improvements

Future versions of the project could include:

- Upgrade from YOLOv3 to a newer YOLO model
- Object tracking using ByteTrack or DeepSORT
- Unique object ID assignment
- True unique-object counting
- Date-range filtering in the dashboard
- Real-time dashboard auto-refresh
- Cloud database integration
- REST API integration
- Docker containerization
- Cloud deployment
- Video file upload and processing
- IP camera/CCTV stream support

---

# 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming
- Computer vision
- Real-time video processing
- Deep-learning model integration
- YOLO object detection
- OpenCV
- Non-Maximum Suppression
- SQL database integration
- SQLite
- Data processing with Pandas
- Data visualization with Streamlit
- Modular application development
- End-to-end project development

---

# 👤 Author

**Chaithra S**

- GitHub: `Chai2003070322`
- LinkedIn: `https://www.linkedin.com/in/chaithra-s`

---

# ⭐ Support

If you find this project useful, consider giving the repository a star.

Contributions, suggestions, and feedback are welcome.