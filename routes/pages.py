from fastapi import APIRouter, Form
from fastapi.responses import FileResponse

router = APIRouter()


# Show home page
@router.get("/")
def home():
    return FileResponse("pages/home.html")


# Show registration page
@router.get("/register")
def register_page():
    return FileResponse("pages/register.html")


# Receive registration form
@router.post("/register")
def register_person(
    name: str = Form(...),
    age: int | None = Form(None),
    gender: str | None = Form(None),
    reason: str = Form(...)
):
    return {
        "message": "Registration received successfully",
        "name": name,
        "age": age,
        "gender": gender,
        "reason": reason
    }


# Show live detection page
@router.get("/live-detection")
def live_detection():
    return FileResponse("pages/live_detection.html")


# Serve CSS
@router.get("/style.css")
def stylesheet():
    return FileResponse("pages/style.css")