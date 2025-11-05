from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus

from api.dependencies.config import conf

# Build the MySQL URL (password URL-encoded)
SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{conf.user}:{quote_plus(conf.password)}"
    f"@{conf.host}:{conf.port}/{conf.database}?charset=utf8mb4"
)

# Engine with pre-ping to avoid stale connections
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# <<< THIS is what models import >>>
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()