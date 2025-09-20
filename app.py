from fastapi import FastAPI, Request
from ultralytics import YOLO

app = FastAPI()
model = YOLO("ripcurrent_model.pt")

@app.post("/predict")
async def predict(request: Request):
    data = await request.json()
    alert_type = data.get("alert_type")
    return {"alert_type": alert_type, "severity": 1.0}  # placeholder
