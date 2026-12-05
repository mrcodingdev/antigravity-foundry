---
name: handoff-review
description: "Prepara ou revisa a passagem de uma tarefa entre pessoas, sessões ou agentes usando a versão entregue, alterações e evidências. Use quando outra pessoa ou ferramenta vai retomar o trabalho ou fazer uma revisão independente."
---

# Handoff e revisão por risco

Use o formato existente no projeto. Se faltar um, adapte os modelos de [entrega](references/entrega.md) e [revisão](references/revisao.md). O protocolo funciona por arquivos ou mensagem e permite inverter implementador e revisor. A passagem exige que alguém envie ou abra o material no ambiente adequado.

## Implementador

- Identifique a tarefa, o aceite, a revisão ou base local e as mudanças anteriores. Informe a referência do diff ou liste os arquivos alterados. Inclua explicitamente arquivos novos ou ignorados que façam parte do trabalho e proteja informações sensíveis.
- Resuma decisões e contratos afetados, incluindo compatibilidade, recuperação e efeitos externos relevantes. Dê um comando ou procedimento de verificação com ambiente, resultado observado e limites.
- Deixe um pedido copiável para a próxima sessão com caminhos acessíveis e a ação esperada. Para artefatos transferidos entre ambientes, registre SHA-256 quando a integridade da versão precisar ser conferida. Hash identifica conteúdo. Autoria e aprovação exigem evidências próprias.

## Revisor

- Confira se a versão entregue corresponde à versão disponível antes de validar. Em divergência, identifique os arquivos ou a revisão afetados e solicite uma entrega atualizada.
- Preserve os arquivos de implementação enquanto durar a revisão. Verifique critérios e caminhos relevantes ao risco. Para cada achado, registre ID, impacto, arquivo ou artefato, cenário, esperado, observado e evidência disponível. Declare hipótese ou limitação quando faltarem dados.
- Conclua como **com achados**, **sem achados no escopo** ou **incompleta**. A conclusão cobre as verificações realizadas e respeita as autorizações do projeto.

## Revisão em duas etapas

Em fluxos críticos, envie primeiro a regra, o ponto de entrada, o estado inicial e os casos sintéticos. O revisor registra a resposta esperada, os efeitos persistidos quando aplicáveis e a asserção que distingue uma falha plausível. Depois, envie a revisão-base, o diff e o procedimento de teste para conferir as expectativas. Registre a ordem efetiva e qualquer limitação de isolamento ou acesso.

O [caso de evento repetido](references/exemplo-evento.md) mostra o conteúdo de cada etapa com dados fictícios.

## Nova rodada

O implementador responde aos achados por ID e cria uma nova revisão da entrega quando houver mudanças. O revisor verifica as correções e os efeitos relacionados. Preserve as rodadas anteriores quando forem úteis para rastrear decisões. Se o mesmo bloqueio persistir, devolva a decisão pendente ao responsável.

**Exemplo.** Um agente prepara uma mudança de esquema, informa a revisão e anexa a validação com dados sintéticos. A sessão revisora confere essa revisão e o caminho de recuperação, registra qualquer teste pendente e devolve os achados por ID.
