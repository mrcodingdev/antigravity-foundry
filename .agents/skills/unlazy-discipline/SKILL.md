---
name: unlazy-discipline
description: "Define verificações executáveis para aceitar uma entrega. Use em mudanças com critérios que precisam ser comprovados por testes, medições ou inspeções reproduzíveis."
---

# Critérios de aceite executáveis

1. Liste os critérios que afetam o resultado. Para cada critério, registre comando ou procedimento, ambiente, dados, sinal de sucesso e evidência.
2. Descubra os testes, scripts e linters do projeto. Use a verificação mais direta para o comportamento pedido. Uma checagem de sintaxe comprova sintaxe. Integração, recuperação e desempenho exigem verificações adequadas a cada afirmação.
3. Execute as checagens pertinentes e registre o resultado observado, incluindo falhas ou passos bloqueados. Revise novamente o que foi afetado por correções.
4. Use `GATES.md` ou o formato existente quando a tarefa exigir um registro durável. Relacione os resultados à revisão examinada e indique o que falta para a decisão de entrega.

Inspirado por [unlazy](https://github.com/Leonxlnx/unlazy).
