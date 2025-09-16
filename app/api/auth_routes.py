from fastapi import APIRouter, Depends
from ..database import get_db, User
from sqlalchemy.orm import Session
from moldel import usuarios

class Routes():
    app= APIRouter()
    # --- Rotas Principais ---
    # Rota de teste para verificar se a API está funcionando
    @app.post('/criar usuario/')
    async def cadastro():
        if not User in usuarios:
            return {"message": "Tabela de usuários não encontrada no banco de dados."}
        else:
            


    # Exemplo de uma rota que acessa o banco de dados
    @app.get('/users/')
    def get_all_users(db: Session = Depends(get_db)): # type: ignore
        """
        Retorna todos os usuários cadastrados no banco de dados.
        """


        
        all_users = db.query(User).all()
        if not all_users:
            return {"message": "Nenhum usuário encontrado."}
        return all_users
