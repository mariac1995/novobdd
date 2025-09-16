from typing import Optional
from datetime import datetime
from sqlalchemy import Column, String, Integer, Boolean, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils import ChoiceType  # Se você planeja usar ChoiceType
from .db import engine

# --- Modelo de Usuário ---
# Este modelo define a estrutura da tabela 'usuarios' no seu banco de dados.

Model = declarative_base()


class User(Model):
    __tablename__ = "usuarios"

    # Use 'Column' com C maiúsculo
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)

    # O método construtor "__init__" é uma boa prática
    def __init__(self, username, email, password_hash, is_active=True, is_admin=False):
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.is_active = is_active
        self.is_admin = is_admin  
    def __repr__(self):
        return f"<User(username='{self.username}', email='{self.email}')>"


# Opcional: Crie as tabelas no banco de dados automaticamente

