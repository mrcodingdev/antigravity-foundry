---
name: metodo-fundido
description: "Coordena mudanças de projeto do pedido à entrega, com especificação, implementação incremental e revisão proporcionais ao risco. Use quando a tarefa exige decidir quanto planejar, validar ou delegar."
---

# Método Fundido

Trabalhe com as regras do projeto, o pedido do usuário e as capacidades reais da sessão. O agente principal pode implementar diretamente. Quando houver colaboração, escolha os papéis conforme a tarefa e mantenha um responsável por arquivo de implementação em cada rodada.

## 1. Entender o resultado

Leia as instruções locais, o estado atual e os arquivos relevantes. Defina o resultado observável. Investigue a causa antes de corrigir um defeito. Resolva decisões reversíveis com o contexto disponível e explicite premissas que afetem a entrega. Pergunte quando uma resposta muda o escopo, o contrato ou a autorização.

Antes de criar algo, procure código, testes e contratos reaproveitáveis no projeto. Consulte documentação primária quando faltar contexto técnico. Confira versão, licença e dependências quando o reaproveitamento incluir materiais externos.

## 2. Dimensionar a mudança

| Situação | Processo |
| --- | --- |
| Local e reversível | Ajuste direto, verificação focada e resumo do resultado. |
| Várias partes ou consumidores | Critérios de aceitação, contrato entre as partes e incrementos verificáveis. Use `spec-driven-development` e `incremental-implementation` quando disponíveis. |
| Impacto difícil de reverter | Planeje compatibilidade, recuperação e evidências. Para permissões, dados persistentes, interfaces públicas e operações irreversíveis, procure revisão independente quando viável e registre o que ficar pendente. |

Uma pergunta conceitual pode ser respondida diretamente. Um plano existente pode ser atualizado em vez de duplicado.

Em mudanças de contrato, siga os pontos de entrada até os consumidores, a persistência e as verificações. Registre o impacto previsto e, depois da implementação, compare-o com o diff e os testes. Informe divergências e lacunas.

## 3. Implementar e verificar

Preserve alterações anteriores e contratos de consumidores. Em cada incremento, compare o resultado com o critério correspondente. Use os testes e ferramentas do projeto. Registre comandos, resultados observados e limites. Separe verificação de sintaxe, comportamento e integração.

## 4. Entregar ou encaminhar

Entregue o resultado, as decisões relevantes e as verificações pendentes. Em troca de sessão ou revisão independente, use `handoff-review` quando disponível. Inclua objetivo, referência da revisão, diff ou lista de alterações, evidências e próxima ação. Se ninguém revisou, registre a revisão como pendente. Operações externas seguem a autorização da tarefa e as regras locais.

**Exemplos.** Corrigir uma mensagem num CLI pede uma reprodução e uma verificação focada. Migrar dados persistidos pede estratégia de compatibilidade, teste de recuperação e revisão de quem conhece o impacto.
