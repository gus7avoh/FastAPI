from pydantic import BaseModel

#permide usar metodos como model_dump() -> transforma o objeto em um dicionario 
# permide usar metodos como model_dump_json() -> transforma o objeto em um json

class Cliente(BaseModel):
    id: int
    nome: str
    telefone: str
    email: str

class ClienteCreate(BaseModel):
    nome: str
    telefone: str
    email: str

class ClienteUpdate(BaseModel):
    nome: str
    telefone: str
    email: str