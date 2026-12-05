# Segurança e proteção de segredos

Escolha os controles pela arquitetura, pelo modelo de ameaça e pelo escopo da mudança.

- **Segredos.** Use o mecanismo aprovado pelo projeto, como o gerenciador de segredos da plataforma, credenciais temporárias, arquivos protegidos ou variáveis de ambiente. Se o projeto usar `.env`, proteja-o contra versionamento e exposição. Templates de configuração usam valores fictícios. Evite incluir segredos em código, relatórios, logs e artefatos de revisão.
- **Autorização.** Aplique permissões no ponto de confiança que controla o recurso. Verifique quem pode executar a ação e quais dados podem ser retornados. Use os papéis e políticas definidos pelo projeto.
- **Dados e saídas.** Valide entradas, parametrize valores nas consultas SQL e codifique saídas conforme o contexto. Registre erros técnicos de forma protegida e mostre mensagens adequadas ao consumidor.
- **Sessões e operações com estado.** Adote controles de sessão conforme a arquitetura. Quando o navegador anexa credenciais automaticamente, avalie CSRF e use a proteção indicada pela stack, como tokens vinculados à sessão quando aplicável.
- **Verificação.** Use evidências estáticas e testes defensivos no ambiente autorizado, com dados sintéticos. O [scanner de staging](../scripts/pre_commit_secrets_shield.py) é uma verificação local complementar.

Para uma revisão focada, consulte [Auditoria defensiva](../skills/cybersecurity-audit/SKILL.md).
