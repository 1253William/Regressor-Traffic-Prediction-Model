from fastapi import FastAPI
from app.model import TrafficModel
from app.schema import PredictRequest, PredictResponse

app = FastAPI(title="ParcSync Traffic ML Service")
model = TrafficModel()

#@route POST /predict
#description Takes feature data and returns a valid congestion response
@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    congestion = model.predict(req.dict())
    cat = "Low" if congestion < 0.3 else ("Medium" if congestion < 0.7 else "High")
    return PredictResponse(predicted_congestion=round(congestion,3), congestion_category=cat)

#@route GET /
#description Returns a status for API health running
@app.get("/")
def root():
    return {"message":"ParcSync.ai Traffic ML API", "status":"running"}
