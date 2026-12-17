# EXEMPLO PROPOSITALMENTE VULNERÁVEL - use apenas para estudo.
import sqlite3


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    consulta = f"SELECT 1 FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    return conn.execute(consulta).fetchone() is not None
