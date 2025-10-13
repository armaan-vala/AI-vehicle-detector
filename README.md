# 🚀 Real-Time Vehicle Detection with YOLOv8 🚀

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-Power!-blueviolet)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange.svg)

An awesome Python application that uses the blazing-fast YOLOv8 model to detect cars, trucks, buses, and motorcycles in real-time from any video source!

---

## <a id="project-demo"></a>

🎥 **Project Demo**

This is where you show off your incredible work!  

![Project Demo GIF](https://github.com/armaan-vala/AI-vehicle-detector/blob/main/videos/demo.gif)

---


## 🗺️ Quick Navigation (Click to Jump!)

- [✨ Key Features](#key-features)
- [🛠️ Tech Stack](#tech-stack)
- [⚙️ How It Works](#how-it-works)
- [🏁 Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [🚀 Usage Instructions](#usage-instructions)
  - [Processing a Video File](#processing-a-video-file)
  - [Using a Live Webcam](#using-a-live-webcam)
- [🔧 Configuration](#configuration)

## <a id="key-features"></a>✨ Key Features

- **Dual-Mode Magic**: Works flawlessly with both pre-recorded videos and live webcam feeds.
- **Blazing Fast AI**: Powered by YOLOv8n, the Nano version, for incredible speed even on regular computers.
- **Smart Filtering**: Intelligently identifies and labels only vehicle classes (car, truck, bus, motorcycle).
- **Total Control**: A simple `config.yaml` file lets you tweak settings without touching the code.
- **100% Offline**: After a one-time model download, it runs entirely on your machine. No internet needed!

## <a id="tech-stack"></a>🛠️ Tech Stack

- **Language**: Python
- **Computer Vision**: OpenCV
- **AI Brains**: Ultralytics YOLOv8
- **Configuration**: PyYAML
- **Progress Bar**: tqdm

## <a id="how-it-works"></a>⚙️ How It Works

The magic happens in a few simple steps:
1.  **Load Config**: The script reads your settings from `config.yaml`.
2.  **Awaken the AI**: The powerful YOLOv8 model is loaded.
3.  **Get Frames**: It grabs video frames one by one from your source.
4.  **Detect & Draw**: The AI scans each frame, finds vehicles, and draws cool bounding boxes around them.
5.  **Create Output**: The final, annotated video is saved or displayed on your screen. BOOM!

## <a id="getting-started"></a>🏁 Getting Started

Let's get this running on your machine in just a few minutes!

### Prerequisites

- Anaconda or Miniconda (to manage our environment).
- A webcam (if you want to try the live mode).

### Installation

1.  **Clone the Repository:**
    Open your terminal and run:
    ```bash
    # Replace the URL with your own repository link
    git clone [https://github.com/your-username/vehicle-detection.git](https://github.com/your-username/vehicle-detection.git)
    cd vehicle-detection
    ```

2.  **Create the Environment:**
    We'll use Conda to keep everything neat and tidy.
    ```bash
    conda create --name vehicle-detector python=3.9 -y
    conda activate vehicle-detector
    ```

3.  **Install Everything You Need:**
    This single command installs all the required libraries. Easy!
    ```bash
    pip install -r requirements.txt
    ```

## <a id="usage-instructions"></a>🚀 Usage Instructions

You're all set! Now for the fun part.

### Processing a Video File

1.  **Drop your video** (like `traffic.mp4`) into the `videos/` folder.
2.  **Edit `config.yaml`** to set the `input_source` to your video's path.
3.  **RUN IT!**
    ```bash
    python main.py
    ```
    Find your masterpiece video in the `output/` folder!

### Using a Live Webcam

1.  **Edit `config.yaml`** to switch to webcam mode and enable the live view.
2.  **GO LIVE!**
    ```bash
    python main.py
    ```
    A window will pop up showing your live feed. Press the **'q'** key on your keyboard to stop.

## <a id="configuration"></a>🔧 Configuration

Want to experiment? The `config.yaml` file is your control panel!

```yaml
# Set the source for detection.
# 0 for the default webcam, or provide a path to a video file like 'videos/traffic.mp4'.
input_source: 'videos/traffic.mp4'  # for pre recorded videos
input_source: 0  # for live webcam

# Path to save the processed output video.
output_path: 'output/result.avi'

# --Model Configuration --
model_name: 'yolov8n.pt'

confidence_threshold: 0.4

# --- Live View Settings ---
# Set to 'true' to show the live detection window when using a webcam or video.
# Set to 'false' to process in the background (faster for video files).
show_live_feed: true