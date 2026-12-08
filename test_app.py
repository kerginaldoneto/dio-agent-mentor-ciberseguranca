import os
import sqlite3
import unittest

from app import autenticar, verificar_senha


class TesteLogin(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        self.addCleanup(self.conexao.close)
        self.conexao.execute(
            "CREATE TABLE contas (usuario TEXT PRIMARY KEY, sal BLOB, verificador BLOB)"
        )
        self.senha = "senha-de-teste"
        for usuario in ("estudante", "d'ávila"):
            sal = os.urandom(16)
            self.conexao.execute(
                "INSERT INTO contas VALUES (?, ?, ?)",
                (usuario, sal, verificar_senha(self.senha, sal)),
            )

    def test_aceita_conta_valida(self):
        self.assertTrue(autenticar(self.conexao, "estudante", self.senha))

    def test_recusa_senha_errada(self):
        self.assertFalse(autenticar(self.conexao, "estudante", "senha-errada"))

    def test_recusa_conta_desconhecida(self):
        self.assertFalse(autenticar(self.conexao, "desconhecido", self.senha))

    def test_trata_apostrofo_como_parte_do_nome(self):
        self.assertTrue(autenticar(self.conexao, "d'ávila", self.senha))
        self.assertFalse(autenticar(self.conexao, "d'ávila junior", self.senha))
