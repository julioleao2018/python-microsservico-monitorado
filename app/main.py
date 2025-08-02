from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from app.api.v1 import processar

app = FastAPI(title="Microserviço para TCC com Clean Architecture")

app.include_router(processar.router, prefix="/v1")

Instrumentator().instrument(app).expose(app)