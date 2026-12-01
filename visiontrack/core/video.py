from collections.abc import Iterator
from pathlib import Path
import cv2
import numpy as np

def read_video_frames(source: str | Path) -> Iterator[tuple[int, np.ndarray]]:
    capture = cv2.VideoCapture(str(source))
    if not capture.isOpened():
        raise ValueError(f"Unable to open video source: {source}")
    index = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            yield index, frame
            index += 1
    finally:
        capture.release()
