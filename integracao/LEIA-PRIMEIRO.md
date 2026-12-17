# Como incorporar este pacote ao projeto existente

Este ZIP contém os arquivos novos e os trechos de integração; não é uma cópia completa do DIO Agent. A base original já está no computador do autor.

1. Abra a pasta `dio agent-safe` no Windows (a raiz que contém `AGENTS.md`). Faça uma cópia de segurança.
2. Extraia o ZIP em uma pasta separada. Copie `imagens`, `reports`, `tests` e `integracao` para a raiz existente.
3. Copie a pasta `skills/vulnerability-analysis` e o arquivo `agent/knowledge/security-basics.md` para os respectivos locais. A versão da skill contém a melhoria de matriz de risco.
4. Preserve o `agent/app.py` que o Hermes corrigiu se quiser publicar exatamente seu trabalho. O `agent/app.py` do ZIP é uma reconstrução segura e testada, não a transcrição integral da tela; use-o se preferir a versão de exemplo deste pacote. Os testes automatizados fornecidos correspondem a esta reconstrução. Se mantiver seu arquivo original, revise e adapte os testes e a descrição antes de publicar.
5. Use `AGENTS-adicoes.md` e `persona-adicao.md` para complementar os arquivos originais, sem substituir o conteúdo inteiro. Acrescente as regras de `gitignore-adicoes.txt` ao `.gitignore` original. Não envie arquivos de configuração pessoal do Hermes.
6. Guarde o README original da DIO como `README-DIO.md` e use o README deste pacote como apresentação principal. Confira atribuição e condições de redistribuição da base antes de publicar; se necessário, publique apenas as adições e referencie o repositório oficial.
7. Abra o terminal na raiz do projeto e execute `hermes`. Teste a skill com o cenário de matriz de risco em `tests/cenarios-agente.md`, registre o resultado e confira a tabela de skills do `AGENTS.md`.
8. Revise os arquivos e imagens antes de enviá-los ao GitHub. Não publique credenciais, bancos reais, arquivos `.env` ou configurações pessoais. As cópias dos prints 01 e 02 ocultam identificadores locais; os originais não foram modificados.

## Nomes das evidências

| Nome enviado | Nome no pacote |
|---|---|
| `{2F94617B-0E28-42E6-875D-132F22AA5728}(1).webp` | `01-instalacao-hermes.webp` |
| `{E99D907F-C01E-4971-9385-59BD8B06D754}.png` | `02-hermes-configurado.png` |
| `problena do SQL.webp` | `03-analise-codigo-sql.webp` |
| `TESTE E CORREÇÃO DO HERMES.webp` | `04-correcao-seguranca.webp` |
| `skil.webp` | `05-skill-vulnerability-analysis.webp` |
| `resposta do Hermes.png` | `06-teste-analise-ubuntu.png` |
