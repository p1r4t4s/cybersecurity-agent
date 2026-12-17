# Integração no AGENTS.md original

Preserve todo o conteúdo original. Aplique as três alterações abaixo manualmente, caso ainda não estejam presentes. Não substitua AGENTS.md por este guia.

## 1. Base de conhecimento

Adicione à lista existente:

```markdown
- `agent/knowledge/security-basics.md`: fundamentos de segurança da informação e análise defensiva; leia quando a conversa envolver segurança.
```

## 2. Tabela de Skills

Adicione esta linha ao final da tabela existente (antes do parágrafo que vem depois da tabela):

```markdown
| Análise de vulnerabilidades | quer compreender falhas, riscos, revisar código próprio ou aprender boas práticas defensivas | `skills/vulnerability-analysis/SKILL.md` |
```

## 3. Seção de segurança

Acrescente ao final do arquivo, sem duplicar se já existir:

```markdown
## Security Skills

O agente possui habilidades relacionadas à segurança:

- vulnerability-analysis

Utilize essa habilidade quando o usuário perguntar sobre:

- vulnerabilidades;
- riscos;
- falhas de segurança;
- boas práticas;
- análise defensiva.

Leia o conhecimento em `agent/knowledge/security-basics.md` e siga o fluxo da skill. Priorize revisão defensiva, evidências e correções seguras.
```

## Persona

Acrescente o conteúdo de `persona-adicao.md` ao final de `agent/persona.md`, preservando a persona original e evitando duplicidades.
