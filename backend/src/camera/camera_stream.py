import asyncio
from typing import Optional, Union

import cv2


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
        "video/x-raw, format=(string)BGR ! appsink max-buffers=1 drop=true sync=false"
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
        self._updated = asyncio.Event()
        self._latest = None
        self._running = self.video_capture.isOpened()
        self._worker = asyncio.create_task(self._capture()) if self._running else None

    def build_camera_capture(self) -> cv2.VideoCapture:
        """
        Builds the camera capture class
        """
        print("Camera being built...")

        video_capture = cv2.VideoCapture(gstreamer_pipeline(flip_method=0), cv2.CAP_GSTREAMER)

        return video_capture

    @property
    def available(self):
        return self._running

    def _read_frame(self):
        success, frame = self.video_capture.read()
        if not success:
            return None
        success, jpeg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 75])
        if not success:
            return None
        return b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + jpeg.tobytes() + b"\r\n"

    async def _capture(self):
        try:
            while self._running:
                frame = await asyncio.to_thread(self._read_frame)
                if frame is None:
                    break
                self._latest = frame
                self._updated.set()
                self._updated.clear()
        finally:
            self._running = False
            self._updated.set()

    async def yield_capture_frames(self):
        previous = None
        while self._running:
            # A slow viewer skips intermediate frames rather than queuing them.
            if self._latest is previous:
                await self._updated.wait()
                continue
            previous = self._latest
            yield previous

    async def close(self):
        self._running = False
        try:
            if self._worker is not None:
                await self._worker
        finally:
            self.video_capture.release()
