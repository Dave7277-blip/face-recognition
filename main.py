from fastapi import FastAPI
from routes.pages import router as pages_router
from routes.detection import router as detection_router


app = FastAPI(
    title="Face Recognition system",
    description="Face Detection and Recognition system",
    version="1.0.0",
)
app.include_router(pages_router)
app.include_router(detection_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}