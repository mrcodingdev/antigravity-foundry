---
name: cybersecurity-audit
description: "Revisa defensivamente alterações de software que afetem permissões, sessões, entradas, dados sensíveis ou dependências. Use para avaliar controles e recomendar correções verificáveis."
---

# Revisão defensiva de segurança

1. Delimite os arquivos, pontos de entrada, papéis e dados afetados. Leia as regras do projeto e identifique as fronteiras de confiança.
2. Confira autorização no servidor e no acesso ao recurso. Revise ciclo de vida de sessão, autenticação, cookies, proteção de operações que alteram estado e mensagens de erro conforme a arquitetura.
3. Revise validação de entrada, parametrização de consultas e codificação de saída. Verifique manuseio de segredos, permissões mínimas, logs sanitizados e dependências.
4. Use análise estática, verificações do projeto e testes defensivos dos controles com dados sintéticos em ambiente aprovado. Se houver um scanner de staging no projeto, use-o como verificação complementar.
5. Registre impacto, arquivo ou controle, evidência, correção proposta e pendências. Distinga achados confirmados no código, hipóteses e limitações da verificação.

Referências de consulta: [OWASP Top 10](https://owasp.org/www-project-top-ten/) e [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).
