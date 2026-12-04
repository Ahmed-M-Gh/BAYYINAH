from fastapi import FastAPI
from .routes import base_route

app = FastAPI(
    title="Bayyinah APIs",
)

app.include_router(base_route)