"""
Login de laboratório, VULNERÁVEL de propósito.

Uso exclusivo para estudo, na sua própria máquina. Não publique este código
em um servidor real.

Falha: a consulta SQL é montada concatenando o que o usuário digita.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-laboratorio')")
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # VULNERÁVEL: a entrada do usuário vira parte do comando SQL.
    query = (
        "SELECT * FROM usuarios WHERE usuario = '" + usuario
        + "' AND senha = '" + senha + "'"
    )
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(conn, usuario, senha) else "Acesso negado")
