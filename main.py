from fastapi import FastAPI, Depends
from src.users.controller import router as users_router


app = FastAPI(
    title="Take home challenge",
    description="Challenge from HackIT ",
    version="1.0"
)

app.include_router(users_router)