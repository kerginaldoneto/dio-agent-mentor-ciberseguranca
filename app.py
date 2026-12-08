"""Login didático para revisar a fronteira entre código SQL e dados."""

import hashlib
import hmac
import sqlite3


def verificar_senha(senha, sal):
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), sal, 600_000)


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    conta = conexao.execute(
        "SELECT sal, verificador FROM contas WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if conta is None:
        return False

    sal, verificador = conta
    return hmac.compare_digest(verificar_senha(senha, sal), verificador)
