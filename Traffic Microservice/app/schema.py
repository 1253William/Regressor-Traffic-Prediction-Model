from pydantic import BaseModel

# data = pd.DataFrame({
#     "hour_of_day": np.random.randint(0, 24, n_samples),
#     "day_of_week": np.random.randint(0, 7, n_samples),
#     "num_cars": np.random.randint(50, 2000, n_samples),
#     "avg_speed": np.random.uniform(5, 80, n_samples),
#     "weather_condition": np.random.choice(["sunny", "rainy", "cloudy"], n_samples),
#     "road_capacity": np.random.randint(500, 2500, n_samples)
# })

class PredictRequest(BaseModel):
    hour_of_day:int
    day_of_week:int
    num_cars: int
    avg_speed:float
    weather_condition:int
    road_capacity: int

class PredictResponse(BaseModel):
    predicted_congestion: float
    congestion_category: str
