from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import bio
from app.routers import chatbot
from app.routers import imaging

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(bio.router)
app.include_router(chatbot.router)
app.include_router(imaging.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to HealthAssist AI"
    }