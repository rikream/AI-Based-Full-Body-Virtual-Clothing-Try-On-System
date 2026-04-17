import cv2
import mediapipe as mp
from typing import List, Tuple, Any

mp_pose = mp.solutions.pose

PoseLandmarkIndex = int


def estimate_pose(image: Any) -> Tuple[Any, List[Tuple[float, float, float, float]]]:
    """Detect body pose landmarks in a single image."""
    with mp_pose.Pose(static_image_mode=True, model_complexity=1, min_detection_confidence=0.5) as pose:
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = pose.process(image_rgb)
        landmarks = []
        if results.pose_landmarks:
            for landmark in results.pose_landmarks.landmark:
                landmarks.append((landmark.x, landmark.y, landmark.z, landmark.visibility))
        return results, landmarks


def draw_pose(image: Any, results: Any) -> None:
    """Draw pose landmarks on an image for debugging."""
    if results.pose_landmarks:
        mp.solutions.drawing_utils.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
        )
