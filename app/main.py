from fastapi import FastAPI
from app.core.config import settings
from app.models import Base
from app.core.database import engine
from app.api.routes import auth, tasks  # <-- добавили tasks

# Создаем таблицы в БД при запуске
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Task Manager API for juniors"
)

# Подключаем роутеры
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])  # <-- добавили

@app.get("/")
def read_root():
    return {"message": "Welcome to Task Manager API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}