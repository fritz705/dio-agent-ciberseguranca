"""
Compara as duas versões do login com as mesmas entradas.

Rode a partir da raiz do projeto:  python lab/testar_login.py
"""

import importlib.util
from pathlib import Path

PASTA = Path(__file__).parent


def carregar(nome: str):
    spec = importlib.util.spec_from_file_location(nome, PASTA / nome / "app.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


CASOS = [
    ("login correto", "admin", "senha-de-laboratorio"),
    ("senha errada", "admin", "chute"),
    ("entrada maliciosa", "admin' --", "qualquer-coisa"),
]

for versao in ("vulneravel", "corrigido"):
    app = carregar(versao)
    conn = app.criar_banco()
    print(f"\n== {versao} ==")
    for descricao, usuario, senha in CASOS:
        resultado = "LIBERADO" if app.login(conn, usuario, senha) else "negado"
        print(f"{descricao:<18} -> {resultado}")
