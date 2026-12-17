# Validação do exemplo Python reconstruído

**Data:** 17/12/2026

Testes executados durante a preparação deste pacote, em ambiente separado do computador do autor, sobre a reconstrução `agent/app.py`. Banco SQLite temporário, sem rede e com entradas fictícias. Não é uma validação do arquivo original produzido pelo Hermes nem uma auditoria completa de segurança.

Comando: `python -B -m unittest discover -s tests -p "test_app.py" -v`

```text
test_hash_invalido (test_app.TestLogin.test_hash_invalido) ... ok
test_login_valido (test_app.TestLogin.test_login_valido) ... ok
test_nome_com_apostrofo (test_app.TestLogin.test_nome_com_apostrofo) ... ok
test_salt_aleatorio (test_app.TestLogin.test_salt_aleatorio) ... ok
test_senha_incorreta (test_app.TestLogin.test_senha_incorreta) ... ok
test_usuario_inexistente (test_app.TestLogin.test_usuario_inexistente) ... ok

----------------------------------------------------------------------
Ran 6 tests in 1.297s

OK
```

Resultado: seis testes aprovados, incluindo autenticação válida, recusa de senha incorreta, usuário inexistente, nome com apóstrofo, salts distintos e rejeição de registro de hash inválido.
