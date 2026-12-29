from contextlib import asynccontextmanager
from fastapi import FastAPI
from pymongo import AsyncMongoClient
from helpers.config import get_settings
from routes import base, data


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()

    app.state.mongo_conn = AsyncMongoClient(
        settings.MONGODB_URL,
        serverSelectionTimeoutMS=3000
    )
    await app.state.mongo_conn.admin.command("ping")
    app.state.db_client = app.state.mongo_conn[settings.MONGODB_DATABASE]

    yield

    await app.state.mongo_conn.close()


app = FastAPI(lifespan=lifespan)

app.include_router(base.base_router)
app.include_router(data.data_router)