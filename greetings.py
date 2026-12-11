
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI!"
    }

# Path parameter endpoint
@app.get("/greet/{name}")
def greet(name: str):
    return {
        "message": f"Hello, {name}! Welcome to FastAPI."
    }

# Query parameter endpoint
@app.get("/add")
def add(a: int, b: int):
    return {
        "a": a,
        "b": b,
        "result": a + b
    }
