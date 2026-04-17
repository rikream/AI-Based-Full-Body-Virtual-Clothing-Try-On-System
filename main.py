import os
import cv2
from pose_estimation import estimate_pose
from overlay import overlay_dress


def main() -> None:
    dress_path = os.path.join("data", "dresses", "dress1.png")
    if not os.path.exists(dress_path):
        raise FileNotFoundError(
            f"Dress image not found: {dress_path}. Place a transparent PNG in data/dresses/."
        )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Unable to open the webcam. Check your camera settings.")

    while True:
        success, frame = cap.read()
        if not success:
            break

        _, landmarks = estimate_pose(frame)
        output = overlay_dress(frame, dress_path, landmarks)

        cv2.imshow("Virtual Try-On", output)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
