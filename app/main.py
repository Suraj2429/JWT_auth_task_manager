from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth_routes import auth_router
from app.routes.user_routes import user_router
from app.routes.task_routes import task_router

app = FastAPI(
    title="Backend Intern Assignment",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(user_router, prefix="/api/v1/user")
app.include_router(task_router, prefix="/api/v1/tasks")

@app.get("/")
def root():
    return {"message": "Backend API running"}
