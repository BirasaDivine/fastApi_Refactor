from fastapi import FastAPI
from routers import tasks

app = FastAPI(
    title="Todo API",
    description="A structured FastAPI project with Routers, Services, and Schemas",
    version="1.0.0"
)

app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Todo API"}