from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Создаем движок подключения к БД
# pool_pre_ping=True помогает автоматически восстанавливать соединение, если оно разорвалось
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

# Создаем фабрику сессий (каждый запрос к API будет получать свою сессию)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Функция-зависимость для получения сессии БД в роутах (эндпоинтах)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()