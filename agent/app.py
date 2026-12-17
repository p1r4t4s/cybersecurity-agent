"""Exemplo educacional reconstruído para revisão defensiva (não é o arquivo integral do Hermes).

Usa SQLite parametrizado, PBKDF2-SHA256, salt aleatório e comparação em tempo
constante. Não é uma aplicação de autenticação pronta para produção.
"""
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing

CAMINHO_BANCO = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000


def criar_hash_senha(senha: str) -> str:
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2)
    return f"pbkdf2_sha256${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, registro: str) -> bool:
    if not isinstance(senha, str) or not isinstance(registro, str):
        return False
    try:
        algoritmo, salt_hex, hash_hex = registro.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        salt, esperado = bytes.fromhex(salt_hex), bytes.fromhex(hash_hex)
        if len(salt) != 16 or len(esperado) != 32:
            return False
        calculado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2)
        return hmac.compare_digest(calculado, esperado)
    except (ValueError, TypeError):
        return False


def fazer_login(usuario: str, senha: str, caminho_banco=CAMINHO_BANCO) -> str:
    try:
        with closing(sqlite3.connect(caminho_banco)) as conexao:
            resultado = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?", (usuario,)
            ).fetchone()
        if resultado and verificar_senha(senha, resultado[0]):
            return "Acesso Permitido!"
    except sqlite3.Error:
        # Em produção, registrar o incidente de forma sanitizada, sem segredos.
        pass
    return "Acesso Negado."
