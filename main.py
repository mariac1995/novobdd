from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session, declarative_base
from app.database import engine, get_db, User
from app.api.auth_routes import Routes



Base = declarative_base()

def lifespan(app: FastAPI):
    """
    Função que define eventos de ciclo de vida da aplicação.
    """
    print("Iniciando a aplicação...")
    # Cria todas as tabelas no banco de dados, se ainda não existirem.
    # Isso é executado automaticamente quando o servidor inicia.
    Base.metadata.create_all(bind=engine)

    yield # A aplicação está rodando

    print("Desligando a aplicação...")


# Cria a instância da sua aplicação FastAPI
app = FastAPI(lifespan=lifespan)
print()

# Inclui as rotas de autenticação no seu aplicativo principal
app.include_router(Routes.app, prefix="/auth", tags=["auth"])
