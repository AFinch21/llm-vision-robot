import asyncio
from fastapi import FastAPI, Response
from fastapi.responses import StreamingResponse
import cv2
import threading
from typing import AsyncGenerator
from contextlib import asynccontextmanager
import uvicorn
from typing import Optional, Union


def gstreamer_pipeline(
    sensor_id=0,
    capture_width=1920,
    capture_height=1080,
    display_width=960,
    display_height=540,
    framerate=30,
    flip_method=0,
):
    return (
        "nvarguscamerasrc sensor-id=%d ! "
        "video/x-raw(memory:NVMM), width=(int)%d, height=(int)%d, framerate=(fraction)%d/1 ! "
        "nvvidconv flip-method=%d ! "
        "video/x-raw, width=(int)%d, height=(int)%d, format=(string)BGRx ! "
        "videoconvert ! "
        "video/x-raw, format=(string)BGR ! appsink"
        % (
            sensor_id,
            capture_width,
            capture_height,
            framerate,
            flip_method,
            display_width,
            display_height,
        )
    )


class Camera:
    """
    A class to handle video capture from a camera.
    """

    def __init__(self, url: Optional[Union[str, int]] = 0) -> None:
        """
        Initialize the camera.

        :param camera_index: Index of the camera to use.
        """
        self.video_capture = self.build_camera_capture()
        self.lock = threading.Lock()

    def build_camera_capture(self) -> cv2.VideoCapture:
        """
        Builds the camera capture class
        """
        print("Camera being built...")

        video_capture = cv2.VideoCapture(gstreamer_pipeline(flip_method=0), cv2.CAP_GSTREAMER)

        return video_capture

    def yield_capture_frames(self):
        print("Camera opened:", self.video_capture.isOpened(), flush=True)

        while True:
            ret_val, frame = self.video_capture.read()
            # print("Frame read:", ret_val, flush=True)

            if not ret_val:
                # print("Stopping: camera read failed", flush=True)
                break

            success, jpg_frame = cv2.imencode(".jpg", frame)
            # print("JPEG encoded:", success, flush=True)

            if not success:
                break

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + jpg_frame.tobytes()
                + b"\r\n"
            )
