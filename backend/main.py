from pathlib import Path
from contextlib import asynccontextmanager
from fastapi import FastAPI, Response
from fastapi.responses import StreamingResponse

from typing import AsyncGenerator
from contextlib import asynccontextmanager
import uvicorn
from typing import Optional, Union

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse


from src.motor_controller import motor_controller
from src.camera.camera_stream import Camera

app = FastAPI()
frontend_dist = Path(__file__).resolve().parent.parent / "frontend" / "tomoro-bot" / "dist"
camera = Camera()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    """
    try:
        yield
    except asyncio.exceptions.CancelledError as error:
        print(error.args)
    finally:
        camera.release()
        print("Camera resource released.")

app = FastAPI(lifespan=lifespan)


@app.get("/api/health")
async def health_check():
    return {"status": "ok"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()
    mc = motor_controller.MotorController()
    try:
        while True:
            data = await websocket.receive_text()
            print(f"Received message: {data}")
            mc.parse_ws_event(data)
            await websocket.send_text(f"You sent: {data}")
    except WebSocketDisconnect:
        print("WebSocket disconnected")


@app.get("/video")
async def video_feed() -> StreamingResponse:
    """
    Video streaming route.

    :return: StreamingResponse with multipart JPEG frames.
    """
    return StreamingResponse(
        camera.yield_capture_frames(),
        media_type='multipart/x-mixed-replace; boundary=frame'
    )


# @app.get("/snapshot")
# async def snapshot() -> Response:
#     """
#     Snapshot route to get a single frame.

#     :return: Response with JPEG image.
#     """
#     frame = camera.get_frame()
#     if frame:
#         return Response(content=frame, media_type="image/jpeg")
#     else:
#         return Response(status_code=404, content="Camera frame not available.")


if frontend_dist.exists():
    @app.get("/{full_path:path}", include_in_schema=False)
    async def serve_frontend(full_path: str):
        requested_file = (frontend_dist / full_path).resolve()
        dist_root = frontend_dist.resolve()

        if requested_file.is_relative_to(dist_root) and requested_file.is_file():
            return FileResponse(requested_file)

        return FileResponse(frontend_dist / "index.html")
