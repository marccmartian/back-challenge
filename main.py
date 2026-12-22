from fastapi import FastAPI, Depends
from src.users.controller import router as users_router


app = FastAPI()

app.include_router(users_router)