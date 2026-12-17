# Projeto 003 — F4NT4SM4 Cybersecurity Agent
## Relatório técnico de desenvolvimento e análise

**Autor:** Matheus Emanuel (F4NT4SM4)  
**Data das evidências:** 17/12/2026  
**Contexto:** desafio educacional da DIO, baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

## 1. Objetivo

Especializar um agente de IA para apoiar o aprendizado de segurança da informação, revisar código próprio, analisar risco e recomendar correções defensivas. A especialização utiliza instruções e conhecimento em Markdown, sem treinamento de um modelo.

## 2. Ambiente e ferramentas

Windows, Visual Studio Code, PowerShell, Hermes Agent, Python e SQLite. O print 02 identifica Hermes v1.0.6 e a indicação de modelo `claude-opus-4.6` via Nous Research naquela tela. O print 06 exibe `welcome` na barra inferior; por isso não se atribui um único modelo a todas as sessões. A versão do Python neste projeto não foi registrada nas seis capturas.

## 3. Desenvolvimento

A instalação do Hermes foi iniciada no terminal integrado. Houve um erro anterior no perfil PowerShell e o comando Hermes não foi inicialmente localizado. Uma sessão posterior demonstra a interface do agente em funcionamento. A causa definitiva do problema de localização não foi comprovada.

A especialização foi construída a partir do roteiro da aula: skill `vulnerability-analysis`, documentação da habilidade, base de conhecimento `security-basics.md`, extensão da persona e registro no `AGENTS.md`. O print 05 mostra o início do SKILL.md. Os demais arquivos foram elaborados durante o acompanhamento, mas as seis imagens não comprovam a presença de todas as alterações no ambiente final.

## 4. Análise de segurança de aplicações

A aula apresentou SQL Injection como tema de estudo. Na captura 03, o código em revisão já apresenta marcadores `?` e parâmetros separados na chamada SQLite. Na captura 04, Hermes relata que não encontrou vulnerabilidade crítica confirmada, menciona uma consulta inválida na versão que diz ter analisado e associa o erro à disponibilidade da autenticação. A imagem 03 não confirma visualmente essa consulta inválida; portanto ela é registrada como relato do agente, não como verificação independente.

Hermes informa que reescreveu a aplicação para usar consultas parametrizadas, hashing PBKDF2-SHA256 com salt, comparação em tempo constante e tratamento de erros do SQLite. A captura mostra parte desse código. Não há execução de testes automatizados nem demonstração de exploração nas capturas originais. Não se atribui CVE, CVSS ou técnica MITRE ATT&CK sem correspondência comprovada. CWE-89 é referência conceitual para SQL Injection, não um achado confirmado neste caso.

O arquivo `agent/app.py` deste pacote é uma reconstrução educacional segura inspirada nos conceitos visíveis e nas versões discutidas, não uma transcrição do código integral do Hermes. Não é solução de produção. Inclui testes locais em banco temporário em `tests/test_app.py`. Seis testes dessa reconstrução foram executados com sucesso em ambiente separado durante a preparação do pacote; consulte [a validação](validacao-exemplo-python.md). Isso não comprova a execução do arquivo original do autor.

## 5. Cenário Ubuntu

A captura 06 mostra orientação para identificar informações de serviços, firewall e versão do Ubuntu, com ressalva sobre autorização e proteção de segredos, seguida de pergunta sobre acesso SSH. Isso evidencia o comportamento de mentoria defensiva. Não há prova de que comandos tenham sido executados, que um servidor tenha sido varrido ou que uma vulnerabilidade tenha sido encontrada. A captura também não prova isoladamente que a skill personalizada foi carregada.

## 6. Melhoria personalizada

A versão preparada para o projeto acrescenta uma matriz qualitativa de risco (impacto × probabilidade), justificativa, estado de evidência e critérios de validação. A matriz tem escala de 1 a 4 e não equivale a CVSS. Os cenários em `tests/cenarios-agente.md` permitem validar a melhoria no Hermes. A execução dessa versão ainda não foi demonstrada nas capturas recebidas.

## 7. Evidências

| Evidência | Registro |
|---|---|
| [01](../imagens/01-instalacao-hermes.webp) | Início da instalação; erro de perfil PowerShell também visível. |
| [02](../imagens/02-hermes-configurado.png) | Interface Hermes em funcionamento. |
| [03](../imagens/03-analise-codigo-sql.webp) | Consulta parametrizada e prompt de revisão AppSec. |
| [04](../imagens/04-correcao-seguranca.webp) | Resposta do Hermes e parte do código reescrito. |
| [05](../imagens/05-skill-vulnerability-analysis.webp) | Metadados e início da skill. |
| [06](../imagens/06-teste-analise-ubuntu.png) | Orientação defensiva para cenário Ubuntu. |

As imagens 01 e 02 possuem ocultação pontual de identificadores locais/sessão nas cópias destinadas à publicação.

## 8. Conclusão

O trabalho demonstra especialização de agentes por arquivos Markdown, revisão defensiva e documentação técnica. O aprendizado inclui distinguir erros de funcionamento de vulnerabilidades, reconhecer a importância da evidência e recomendar controles proporcionais. A revisão do código e a resposta Ubuntu estão documentadas; a ativação da versão personalizada da skill e a validação do código originalmente gerado pelo Hermes permanecem pendentes de evidência.
