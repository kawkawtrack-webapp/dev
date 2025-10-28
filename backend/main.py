from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from db.database import engine
from routers import food_scanner, badges, emotion_detection, auth, demo, dashboard, health, nutrition

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(health.router)
app.include_router(nutrition.router)
app.include_router(food_scanner.router)
app.include_router(badges.router)
app.include_router(emotion_detection.router)
app.include_router(demo.router)

origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"Hello": "World"}