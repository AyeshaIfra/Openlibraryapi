from fastapi import FastAPI

from app.db.session import engine
from app.db.base import Base

import app.models.book

from app.api.books import (
    router
)


app = FastAPI()


@app.on_event(
    "startup"
)
async def startup():

    async with (
        engine.begin()
    ) as conn:

        await conn.run_sync(
            Base.metadata.create_all
        )


app.include_router(
    router
)


@app.get("/")
async def home():

    return {
        "message":
        "DB connected"
    }