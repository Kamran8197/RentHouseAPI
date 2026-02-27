from fastapi import FastAPI
from database import engine
from sqlmodel import SQLModel
from routers import houses, bookings

app = FastAPI()

SQLModel.metadata.create_all(engine)

app.include_router(houses.router)
app.include_router(bookings.router)