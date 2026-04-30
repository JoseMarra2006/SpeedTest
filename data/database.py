import sqlite3
import pandas as pd
from datetime import datetime

DB_PATH = "medicoes.db"

def iniciar_banco():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_hora DATETIME,
            download REAL,
            upload REAL,
            ping REAL,
            sinal INTEGER
        )
    """)
    conn.commit()
    conn.close()

def salvar_medicao(download, upload, ping, sinal):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO historico (data_hora, download, upload, ping, sinal) VALUES (?, ?, ?, ?, ?)",
        (datetime.now(), download, upload, ping, sinal)
    )
    conn.commit()
    conn.close()

def obter_historico_mes_atual():
    agora = datetime.now()
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM historico WHERE strftime('%Y-%m', data_hora) = ?",
        conn,
        params=(agora.strftime("%Y-%m"),)
    )
    conn.close()
    return df
