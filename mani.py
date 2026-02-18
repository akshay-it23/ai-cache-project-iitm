from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Working"}

@app.get("/analytics")
def analytics():
    return {"status": "analytics working"}
