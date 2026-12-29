# Techlog Solutions API

API REST para cadastro de clientes, feita com **FastAPI** e **SQLite**. É um projeto de estudo com um CRUD completo, organizado em rotas, modelos e repositório.

## Tecnologias

- Python 3.11+
- FastAPI e Uvicorn
- Pydantic, para validação dos dados
- SQLite, pelo módulo `sqlite3` do Python

## Como executar

```bash
git clone https://github.com/gus7avoh/FastAPI.git
cd FastAPI/techlog-solutions

python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Linux e macOS
source .venv/bin/activate
```

Instale as dependências e inicie a API:

```bash
pip install "fastapi[standard]"
uvicorn app.main:app --reload
```

A API fica em `http://127.0.0.1:8000`, com documentação interativa em `http://127.0.0.1:8000/docs`. A tabela `clientes` é criada automaticamente na primeira execução.

## Rotas

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/` | Verifica se a API está ativa |
| `GET` | `/front` | Página HTML simples de status |
| `GET` | `/clientes/list` | Lista todos os clientes |
| `GET` | `/clientes/select/{cliente_id}` | Busca um cliente; retorna `null` se não existir |
| `POST` | `/clientes/insert` | Cadastra um cliente |
| `PUT` | `/clientes/put/{cliente_id}` | Atualiza um cliente |
| `DELETE` | `/clientes/delete/{cliente_id}` | Exclui um cliente |

Corpo usado no cadastro e na atualização:

```json
{
  "nome": "Ana Souza",
  "telefone": "31900000000",
  "email": "ana@example.com"
}
```

## Estrutura

```text
techlog-solutions/app/
├── main.py                       # aplicação e rotas gerais
├── rotas/cliente.py              # endpoints de clientes
├── modelos/cliente.py            # modelos Pydantic
├── modelos/ClienteRepositorio.py # acesso ao SQLite (singleton)
└── repositorio/clientes.db       # banco de dados local
```

## Autor

**Gustavo Henrique Alves Maciel** · [GitHub](https://github.com/gus7avoh) · [LinkedIn](https://www.linkedin.com/in/gustavoham/)
