from fastapi import APIRouter
from backend.schemas.requests import ForecastRequest

router = APIRouter(
    prefix="/forecasting",
    tags=["Forecasting"]
)


# Predict future product demand
@router.post("/predict")
def predict_demand(request: ForecastRequest):

    predicted_demand = (
        request.current_sales * request.growth_rate
    )

    return {
        "success": True,
        "product_id": request.product_id,
        "current_sales": request.current_sales,
        "growth_rate": request.growth_rate,
        "predicted_demand": round(predicted_demand, 2),
        "method": "Baseline growth calculation"
    }


# Check forecasting module status
@router.get("/status")
def forecasting_status():

    return {
        "success": True,
        "forecasting_module": "available"
    }