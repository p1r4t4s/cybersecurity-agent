"""Testes locais de autenticação em banco temporário, sem rede ou dados reais."""
import importlib.util
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

spec = importlib.util.spec_from_file_location("app", Path(__file__).resolve().parents[1] / "agent" / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "laboratorio.db"
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("CREATE TABLE usuarios (username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)")
            conn.execute("INSERT INTO usuarios VALUES (?, ?)", ("usuario_teste", app.criar_hash_senha("senha-ficticia")))
            conn.commit()

    def test_login_valido(self):
        self.assertEqual(app.fazer_login("usuario_teste", "senha-ficticia", self.db), "Acesso Permitido!")

    def test_senha_incorreta(self):
        self.assertEqual(app.fazer_login("usuario_teste", "outra-senha", self.db), "Acesso Negado.")

    def test_usuario_inexistente(self):
        self.assertEqual(app.fazer_login("inexistente", "senha-ficticia", self.db), "Acesso Negado.")

    def test_nome_com_apostrofo(self):
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("INSERT INTO usuarios VALUES (?, ?)", ("D'Angelo", app.criar_hash_senha("senha-ficticia")))
            conn.commit()
        self.assertEqual(app.fazer_login("D'Angelo", "senha-ficticia", self.db), "Acesso Permitido!")

    def test_salt_aleatorio(self):
        self.assertNotEqual(app.criar_hash_senha("exemplo"), app.criar_hash_senha("exemplo"))

    def test_hash_invalido(self):
        self.assertFalse(app.verificar_senha("exemplo", "registro-invalido"))


if __name__ == "__main__":
    unittest.main()
