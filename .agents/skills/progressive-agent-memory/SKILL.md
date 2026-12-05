---
name: progressive-agent-memory
description: "Recupera contexto de projeto de forma progressiva e prepara a retomada de uma tarefa. Use ao continuar trabalho de outra sessão ou registrar decisões duráveis e pendências."
---

# Contexto progressivo

## Recuperar

Comece pelo resumo da tarefa, pelas instruções locais e pelo estado da versão atual. Procure decisões e evidências relacionadas à próxima ação. Leia arquivos completos apenas quando o resumo não resolver uma questão que afeta a tarefa. Verifique versão e atualidade antes de confiar em registros anteriores.

Separe instruções vigentes, decisões confirmadas e hipóteses. Em caso de divergência entre um registro antigo e o trabalho atual, confira a origem e a versão de cada um e registre a premissa decisiva.

Recupere na ordem índice, decisão relevante e registro bruto. Confira o ambiente e a branch ou revisão na origem do registro antes de aplicá-lo à tarefa atual. Quando resumir logs, preserve o código de saída, a falha relevante e a conclusão. Consulte o original se a ordem ou um trecho omitido puder mudar o diagnóstico.

## Registrar

Prefira atualizar a fonte que o projeto já usa. Guarde contexto curto e verificável:

- Objetivo e estado atual.
- Decisões duráveis e por que importam.
- Referência da versão, arquivos e verificações relevantes.
- Pendências e próxima ação concreta.

Registre referências a arquivos e configurações de exemplo. Mantenha credenciais, dados pessoais e valores de ambientes fora do resumo e dos artefatos de passagem. Para compartilhar a responsabilidade pela tarefa, acompanhe o contexto com uma entrega de `handoff-review` quando disponível. Persistência e recuperação entre sessões dependem das ferramentas disponíveis.

**Exemplo.** Ao retomar uma migração, abra a decisão e o último relatório. Compare a versão registrada com a revisão atual e leia apenas os scripts relevantes para o próximo passo.
