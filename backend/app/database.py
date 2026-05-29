from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings

# O argumento 'check_same_thread' é necessário apenas para o SQLite
connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependência que as rotas usarão para abrir/fechar conexões
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()