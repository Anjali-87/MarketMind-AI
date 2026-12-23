from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes import products
from backend.routes import inventory
from backend.routes import forecasting
from backend.routes import agents
from backend.routes import audit
from backend.routes import sellers
from backend.routes import orders
from backend.routes import payments

app = FastAPI(
    title="MarketMind AI",
    description="AI-powered E-commerce Management Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(inventory.router)
app.include_router(forecasting.router)
app.include_router(agents.router)
app.include_router(audit.router)
app.include_router(sellers.router)
app.include_router(orders.router)
app.include_router(payments.router)

@app.get("/")
def home():
    return {
        "message": "MarketMind AI Backend is running successfully!",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}