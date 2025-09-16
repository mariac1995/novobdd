from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

# Configuração do seu banco de dados
database_url = 'mysql+mysqlconnector://root:12345678@127.0.0.1:3306/hackathon'
engine = create_engine(database_url, echo=True)

# Fábrica de sessões do banco de dados
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
class_=Session,bind=engine)

# Função para obter uma sessão de banco de dados (dependência do FastAPI)
def get_db():
    session: Session = SessionLocal()

    try:
        yield session
    except Exception as err:
        session.rollback()
        raise err
    finally:
        session.close()
        