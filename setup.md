AI_FullBody_Virtual_TryOn/
│
├── main.py
├── dresses/
│   ├── dress1.png
│   └── dress2.png
│
├── requirements.txt
└── README.md

🧠 1. SOFTWARE REQUIREMENTS
🔹 Programming Language
    Python 3.10

#required libraries
mediapipe
opencv-python
numpy
pillow

#What each one does (important to know):

MediaPipe
Full-body pose estimation
Human body segmentation
Uses pre-trained ML models

OpenCV
Webcam access
Image processing
Overlaying dress on video frames

NumPy
Mathematical calculations
Coordinate & size computations

💻 2. HARDWARE REQUIREMENTS

Minimum required:
Laptop / Desktop
Webcam (built-in is enough)
Minimum 4 GB RAM (8 GB recommended)

Any OS:
Windows ✔
Linux ✔
macOS ✔

No GPU required ❌
CPU is enough 👍


📁 Folder structure
AI_FullBody_Virtual_TryOn/
│
├── main.py
├── dresses/
│   ├── dress1.png
│   └── dress2.png
│
├── requirements.txt
└── README.md

👗 Dress Image Requirements (VERY IMPORTANT)
Your dress images must be:
PNG format
Transparent background
Full-body (top to bottom)
Straight standing pose
Front view only

-> Side view dresses will fail
-> Background image will fail

# DATA REQUIREMENTS
No manual dataset collection

# Uses pre-trained AI models
Models trained on large-scale human pose datasets (built into MediaPipe)
This is a big advantage for a student project.


🧠 Role of each
🤖 MediaPipe

👉 “Brain” of your system

Detects body parts
Gives coordinates (shoulders, etc.)
Helps you decide where to place cloth
🖼️ Pillow

👉 “Image handler”

Loads cloth image (PNG)
Handles transparency
Helps display/save image
⚙️ OpenCV

👉 “Worker”

Resizes cloth
Places (overlays) it on body
Does actual processing
🎯 How they work together
1. Load images → Pillow
2. Detect body → MediaPipe
3. Calculate position → (your logic)
4. Overlay cloth → OpenCV
5. Show result → Pillow / Streamlit
🔥 Simple analogy
MediaPipe → “Where should shirt go?”
OpenCV → “Put the shirt there”
Pillow → “Handle the image nicely”