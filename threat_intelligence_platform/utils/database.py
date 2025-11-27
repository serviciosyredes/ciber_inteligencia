from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

def init_db(database_url: str = 'sqlite:///threat_intelligence.db'):
    """Inicializar base de datos."""
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)

def get_session():
    """Obtener sesión de base de datos."""
    Session = init_db()
    return Session()
