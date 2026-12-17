# Projeto 003 — F4NT4SM4 Cybersecurity Agent

> Especialização educacional do DIO Agent para análise defensiva de vulnerabilidades.

**Autor da especialização:** Matheus Emanuel (F4NT4SM4) · **Base:** [DIO Agent — Digital Innovation One](https://github.com/digitalinnovationone/dio-agent) · **Ambiente:** Hermes Agent, Windows e VS Code.

## Objetivo

Transformar o mentor de estudos em um assistente de segurança da informação capaz de entender o contexto, explicar falhas, avaliar riscos e recomendar correções. Não há treinamento de modelo: a especialização é feita em Markdown.

## Especialização e arquivos

| Arquivo | Finalidade |
|---|---|
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Fluxo de revisão defensiva e matriz de risco |
| [README da skill](skills/vulnerability-analysis/README.md) | Guia de utilização |
| [security-basics.md](agent/knowledge/security-basics.md) | Base de conhecimento |
| [Adições ao AGENTS.md](integracao/AGENTS-adicoes.md) | Instruções para integração com o agente original |
| [Adição à persona](integracao/persona-adicao.md) | Especialização do mentor |
| [app.py](agent/app.py) | Exemplo seguro reconstruído de autenticação SQLite |
| [Testes Python](tests/test_app.py) | Testes locais com dados fictícios |
| [Cenários Hermes](tests/cenarios-agente.md) | Roteiro de validação da skill |

## Como executar no Hermes

1. Obtenha a base oficial do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e instale o [Hermes Agent](https://hermes-agent.nousresearch.com/docs) conforme sua documentação.
2. Copie os arquivos novos para a raiz correspondente, preservando os arquivos originais. Consulte [o guia de integração](integracao/AGENTS-adicoes.md) para atualizar `AGENTS.md` e `agent/persona.md`. Preserve o README original da DIO (por exemplo, como `README-DIO.md`) se for substituir a apresentação principal por esta.
3. Abra a pasta que contém o `AGENTS.md` no VS Code e, no terminal dessa pasta, execute `hermes`.
4. Solicite: “Use a skill vulnerability-analysis para revisar defensivamente agent/app.py. Explique os achados, impacto, probabilidade, severidade e como validar correções sem modificar arquivos.”
5. Para o exemplo Python, execute `python -m unittest discover -s tests -p "test_app.py"` na raiz. Os testes criam um banco temporário, sem rede e sem credenciais reais.

## Melhoria personalizada

A skill inclui uma matriz qualitativa de impacto e probabilidade, diferencia hipóteses de achados confirmados e exige critérios de validação. Essa classificação interna não é CVSS. A melhoria está definida no arquivo e ainda requer execução documentada no Hermes.

## Resultados registrados

- Instalação e uso do Hermes no VS Code.
- Revisão de código de login SQLite; o agente não confirmou SQL Injection na versão parametrizada analisada.
- Proposta de autenticação mais segura com hashing de senha e parâmetros SQL.
- Desenvolvimento da skill de segurança e resposta defensiva a um cenário Ubuntu.
- A captura de correção não comprova testes do código integral original; o código publicado neste pacote é uma reconstrução educacional. A execução da matriz personalizada também não foi comprovada pelos seis prints originais.

## Evidências

| Print | Descrição |
|---|---|
| [01](imagens/01-instalacao-hermes.webp) | Instalação |
| [02](imagens/02-hermes-configurado.png) | Hermes aberto |
| [03](imagens/03-analise-codigo-sql.webp) | Revisão AppSec |
| [04](imagens/04-correcao-seguranca.webp) | Correção proposta |
| [05](imagens/05-skill-vulnerability-analysis.webp) | Skill |
| [06](imagens/06-teste-analise-ubuntu.png) | Cenário Ubuntu |

## Relatórios

- [Relatório técnico](reports/relatorio-tecnico.md)
- [Registro de andamento](reports/relatorio-andamento.md)
- [Defesa e prevenção](reports/relatorio-defesa-prevencao.md)
- [Validação do exemplo Python reconstruído](reports/validacao-exemplo-python.md) — seis testes locais aprovados durante a preparação deste pacote.

## Referências

- [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — documentação](https://hermes-agent.nousresearch.com/docs)
- [Python — SQLite](https://docs.python.org/3/library/sqlite3.html)
- [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP — Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [CWE](https://cwe.mitre.org/), [MITRE ATT&CK](https://attack.mitre.org/) e [FIRST CVSS](https://www.first.org/cvss/)

## Escopo e créditos

Projeto acadêmico com foco em revisão defensiva de código próprio, aprendizado e prevenção. Não contém credenciais reais ou testes de exploração. A base e o roteiro inicial são da DIO; as adaptações e documentação correspondem ao desafio educacional. Preserve os créditos e verifique os termos de redistribuição do projeto base antes de publicar.
