# Fundamentos de Segurança da Informação

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados.

## Ameaça

Uma ameaça representa algo que pode explorar uma vulnerabilidade.

## Risco

Risco é a combinação entre:

- probabilidade;
- impacto.

## Princípios de Segurança

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

### Disponibilidade

Garantir que sistemas continuem funcionando.

## Boas práticas

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.

## Complemento do projeto

- CWE categoriza tipos de fraqueza; CVE identifica vulnerabilidades publicamente catalogadas. Uma falha em código didático pode ter CWE sem CVE.
- CVSS descreve severidade técnica segundo critérios específicos; não substitui a avaliação contextual de risco.
- MITRE ATT&CK organiza comportamentos adversários; uma falha isolada não comprova uma técnica executada.
- Consultas parametrizadas separam dados de instruções SQL. Senhas devem ser verificadas por meio de funções adequadas de derivação de chave com salt, nunca armazenadas em texto simples.
- Evidências devem ser reproduzíveis e hipóteses claramente marcadas. A ausência de um achado não comprova ausência de vulnerabilidades.
