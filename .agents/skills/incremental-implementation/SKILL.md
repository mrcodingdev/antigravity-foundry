---
name: incremental-implementation
description: "Divide mudanças de implementação em incrementos verificáveis. Use quando uma tarefa cruza componentes, envolve integração ou é grande demais para validar com confiança de uma vez."
---

# Implementação incremental

1. Confira o estado inicial dos arquivos e preserve alterações preexistentes. Se houver colaboração, acerte o responsável por arquivo e o contrato nas fronteiras.
2. Escolha um recorte que produza um resultado observável. Prefira um fluxo vertical pequeno. Quando as partes precisam evoluir separadamente, comece pelo contrato. Quando uma dependência incerta pode invalidar o plano, verifique-a primeiro.
3. Faça a menor mudança coerente com o recorte e preserve o comportamento de consumidores existentes. Para bugs, reproduza antes da correção quando possível e adicione uma regressão se a suíte atual não cobrir o caso.
4. Execute a verificação mais rápida que prove o incremento. Resolva falhas associadas ao recorte antes de avançar. Registre bloqueios e testes que dependam de recursos indisponíveis.
5. No fim, percorra o fluxo pela entrada normal, rode as verificações de integração pertinentes e revise o diff para manter o escopo combinado.

Em mudanças de dados ou contratos, planeje estados intermediários, falhas parciais e recuperação conforme o risco. Use flags, commits ou worktrees quando servirem ao projeto e à tarefa.

**Exemplo.** Em uma exportação de dados, valide primeiro um arquivo pequeno pela entrada normal, depois preserve compatibilidade de formatos e por fim verifique volume e falhas de escrita.
