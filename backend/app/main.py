from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.products import router as products_router
from app.api.auth import router as auth_router
from app.api import cart
from app.api import orders
app = FastAPI(
    title="ShopSphere API",
    description="Backend API for the E-Commerce Production DevOps Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products_router)
app.include_router(auth_router)
app.include_router(cart.router)
app.include_router(orders.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to ShopSphere API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "shopsphere-backend"
    }
