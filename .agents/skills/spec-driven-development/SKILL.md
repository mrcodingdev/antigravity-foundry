---
name: spec-driven-development
description: "Transforma um pedido aberto em critérios de aceitação e um plano curto. Use em funcionalidades ou mudanças que afetam contratos, consumidores, dados ou decisões difíceis de reverter."
---

# Especificação proporcional

Comece pelas instruções e pelos contratos existentes. Consulte a documentação e o comportamento atual antes de perguntar. Use perguntas focadas no que altera a solução, como quem pode executar uma ação, o que acontece numa falha e quais clientes antigos precisam continuar funcionando.

Registre o suficiente para implementar e verificar:

- **Objetivo:** resultado observável para o usuário ou consumidor.
- **Escopo:** superfícies afetadas, restrições e decisões pendentes.
- **Contrato:** entradas, saídas, falhas, permissões e compatibilidade relevantes à tarefa.
- **Aceite:** exemplos verificáveis do fluxo principal e dos casos de borda. Inclua evidência esperada, como teste, saída, comparação ou inspeção.
- **Plano:** incrementos e dependências, com a etapa de validação de cada um. Em mudanças de alto impacto, inclua recuperação ou reversão.

Para contratos, diga quem pode executar ou consultar a ação, o que deve persistir e o que acontece na rejeição. Quando um termo de domínio tiver mais de uma interpretação, confirme a diferença com um caso de fronteira e use a definição acordada no aceite.

Mantenha a especificação no formato que o projeto já usa. Em um ajuste pequeno, um critério na própria tarefa basta. Atualize a especificação se o contrato mudar durante a implementação.

**Exemplo.** Para adicionar saída JSON a um CLI, aceite que o formato atual permaneça como padrão, que JSON tenha um esquema documentado e que uma falha preserve o código de saída esperado. Verifique os dois modos e um cenário de erro.
