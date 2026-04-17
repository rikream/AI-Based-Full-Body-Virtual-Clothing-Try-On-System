import os
from typing import List, Tuple
import cv2
import numpy as np
from PIL import Image

LEFT_SHOULDER = 11
RIGHT_SHOULDER = 12
LEFT_HIP = 23
RIGHT_HIP = 24


def _normalize_landmarks(landmarks: List[Tuple[float, float, float, float]], frame_shape: Tuple[int, int]) -> List[Tuple[int, int]]:
    height, width = frame_shape
    points = []
    for x, y, _, _ in landmarks:
        px = int(max(0, min(width - 1, x * width)))
        py = int(max(0, min(height - 1, y * height)))
        points.append((px, py))
    return points


def overlay_dress(frame: np.ndarray, dress_path: str, landmarks: List[Tuple[float, float, float, float]]) -> np.ndarray:
    """Overlay a dress image onto the person using pose landmarks."""
    if not landmarks or not os.path.exists(dress_path):
        return frame

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    dress_image = Image.open(dress_path).convert("RGBA")
    normalized = _normalize_landmarks(landmarks, frame.shape[:2])

    if len(normalized) <= max(LEFT_HIP, RIGHT_HIP):
        return frame

    left_shoulder = normalized[LEFT_SHOULDER]
    right_shoulder = normalized[RIGHT_SHOULDER]
    left_hip = normalized[LEFT_HIP]
    right_hip = normalized[RIGHT_HIP]

    x_min = min(left_shoulder[0], right_shoulder[0])
    x_max = max(left_shoulder[0], right_shoulder[0])
    y_min = min(left_shoulder[1], right_shoulder[1])
    y_max = max(left_hip[1], right_hip[1])

    dress_width = max(1, int((x_max - x_min) * 1.2))
    dress_height = max(1, int((y_max - y_min) * 1.4))
    x_offset = max(0, x_min - int(0.1 * dress_width))
    y_offset = max(0, y_min - int(0.1 * dress_height))

    dress_resized = dress_image.resize((dress_width, dress_height), Image.ANTIALIAS)
    background = Image.fromarray(frame_rgb)
    background.paste(dress_resized, (x_offset, y_offset), dress_resized)

    return cv2.cvtColor(np.array(background), cv2.COLOR_RGB2BGR)
