
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import booking

# Create the FastAPI application
app = FastAPI(title="Vehicle Service Booking Management System")


# This allows the React frontend to call the FastAPI backend APIs
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Allow requests from any frontend origin during development
    allow_credentials=True,   # Allow credentials if needed
    allow_methods=["*"],      # Allow all HTTP methods
    allow_headers=["*"],      # Allow all request headers
)

# Connect booking API routes to the main FastAPI application
app.include_router(booking.router)

@app.get("/")
def root():
    return {"message": "Vehicle Service Booking API is running"}