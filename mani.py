from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Working"}

@app.get("/analytics")
def analytics():
    return {
        "hitRate": 0.48,
        "totalRequests": 57543,
        "cacheHits": 27620,
        "cacheMisses": 29922,
        "cacheSize": 1500,
        "costSavings": 3.00,
        "savingsPercent": 48,
        "strategies": [
            "exact match",
            "semantic similarity",
            "LRU eviction",
            "TTL expiration"
        ]
    }
