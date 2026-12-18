"""
Login de laboratório, CORRIGIDO.

Mesma lógica de lab/vulneravel/app.py, agora com consulta parametrizada:
o banco recebe o comando e os dados separados, então a entrada do usuário
nunca é interpretada como SQL.

Observação: em um sistema real a senha também não ficaria em texto puro.
Ela seria guardada como hash (bcrypt, scrypt ou Argon2). Aqui o foco é só
a injeção de SQL.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES (?, ?)", ("admin", "senha-de-laboratorio"))
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # CORRIGIDO: "?" são marcadores de parâmetro. Os valores vão como dados,
    # separados do comando SQL, e não podem ser reinterpretados como sintaxe.
    # SELECT 1 evita trazer as colunas desnecessárias para a comparação.
    query = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(query, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(conn, usuario, senha) else "Acesso negado")
