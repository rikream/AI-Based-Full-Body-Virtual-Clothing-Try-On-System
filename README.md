# AI-Based Full Body Virtual Clothing Try-On System

A minimal prototype that demonstrates a full-body virtual try-on pipeline using MediaPipe pose estimation and transparent dress overlay.

## Project structure

```
AI-Based-Full-Body-Virtual-Clothing-Try-On-System/
│
├── main.py                 # Entry point
├── pose_estimation.py      # Pose detection
├── overlay.py              # Dress overlay logic
│
├── data/
│   └── dresses/            # Dress images
│       ├── dress1.png
│       └── dress2.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Usage

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Place your dress PNG files in `data/dresses/`.
3. Run the application:

```bash
python main.py
```

4. Press `q` to quit the webcam preview.

## Notes

- `main.py` captures webcam frames, detects body pose, and overlays a dress image from `data/dresses/dress1.png`.
- Dress images should include transparency to work correctly.
