import sqlite3
import json
from datetime import datetime

DB_NAME = "historico.db"

def init_db():
    """Cria a tabela no banco SQLite se ela ainda não existir."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pergunta TEXT NOT NULL,
            resposta TEXT NOT NULL,
            fontes TEXT NOT NULL,
            data_hora TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def salvar_historico(pergunta: str, resposta: str, fontes: list):
    """Salva uma nova consulta no banco de dados."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    fontes_json = json.dumps(fontes, ensure_ascii=False)
    data_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute(
        "INSERT INTO consultas (pergunta, resposta, fontes, data_hora) VALUES (?, ?, ?, ?)",
        (pergunta, resposta, fontes_json, data_atual)
    )
    conn.commit()
    conn.close()