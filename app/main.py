from fastapi import FastAPI

from app.database import engine, Base

from app.routers import auth
from app.routers import test
from app.routers import workflow
from app.routers import request
from app.routers import approval
from app.routers import logs



from app.models import (
    user,
    workflow as workflow_model,
    request as request_model,
     approval as approval_model,
    audit
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(test.router)
app.include_router(workflow.router)
app.include_router(request.router)
app.include_router(approval.router)
app.include_router(logs.router)


@app.get("/")
def home():
    return {"message": "API Running"}