from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import random
import asyncio
import os

app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def home():
    with open(os.path.join("static", "index.html"), "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    # Initial values
    altitude = 0
    battery = 100
    latitude = 17.3850
    longitude = 78.4867

    try:
        while True:  # Runs until you stop server (CTRL + C)

            altitude += random.uniform(1, 5)
            speed = random.uniform(20, 90)
            battery -= random.uniform(0.5, 2.0)
            latitude += random.uniform(0.0001, 0.0005)
            longitude += random.uniform(0.0001, 0.0005)

            data = {
                "altitude": round(altitude, 2),
                "speed": round(speed, 2),
                "battery": max(round(battery, 2), 0),
                "latitude": round(latitude, 5),
                "longitude": round(longitude, 5)
            }

            await websocket.send_json(data)

            # Random delay below 10 seconds (1–9 sec)
            delay = random.uniform(1, 9)
            await asyncio.sleep(delay)

    except WebSocketDisconnect:
        print("Client disconnected")
