import sqlite3
import os
from app.modelos.cliente import Cliente

class ClienteRepositorio:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

            parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            db_path = os.path.join(parent_dir, "repositorio/clientes.db")

            cls._instance.conn = sqlite3.connect(db_path, check_same_thread=False)

        return cls._instance

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                telefone TEXT,
                email TEXT
            )
        """)
        self.conn.commit()
        cursor.close()

    def inserir(self, nome, telefone, email):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO clientes (nome, telefone, email) VALUES (?, ?, ?)",
            (nome, telefone, email)
        )
        self.conn.commit()
        cursor.close()

    def listar(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clientes")
        dados = cursor.fetchall()

        clientes_list = []
        for dado in dados:
            clientes_list.append(Cliente(
                id=dado[0],
                nome=dado[1],
                telefone=dado[2],
                email=dado[3]
            ))

        cursor.close()
        return clientes_list
    
    def buscar_por_id(self, id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE id = ?", (id,))
        dado = cursor.fetchone()
        cursor.close()

        if dado:
            return Cliente(
                id=dado[0],
                nome=dado[1],
                telefone=dado[2],
                email=dado[3]
            )
        else:
            return None
    
    def excluir(self, id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = ?", (id,))
        self.conn.commit()
        cursor.close()
    
    def atualizar(self, id, nome, telefone, email):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE clientes SET nome = ?, telefone = ?, email = ? WHERE id = ?",
            (nome, telefone, email, id)
        )
        self.conn.commit()
        cursor.close()