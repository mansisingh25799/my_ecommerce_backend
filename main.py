from fastapi import FastAPI
from my_ecommerce_backend.routers import products, auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="My E-commerce API",
    description="Backend API for managing products in the e-commerce store",
    version="1.0.0"
)

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Welcome to My E-commerce API",
        "available_endpoints": {
            "GET /products": "Get all products or filter by category using ?category=",
            "POST /register": "Register a new user",
            "POST /login": "Login a user",
            "Docs": "/docs",
            "ReDoc": "/redoc"
        }
    }

app.include_router(products.router)
app.include_router(auth.router)