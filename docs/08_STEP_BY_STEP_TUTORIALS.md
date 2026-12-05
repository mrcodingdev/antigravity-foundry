# Tutoriais do Antigravity Foundry

## Configurar

1. Clone o Foundry e consulte o [catálogo](04_SKILLS_CATALOG.md).
2. Escolha as skills de que seu projeto precisa. Copie cada pasta completa para o local de skills do seu agente. O [guia de instalação](PORTABLE_FOUNDRY.md) também explica como instalar o núcleo ou selecionar itens dele.
3. Abra uma sessão na raiz do projeto. Mencione a skill e descreva o resultado esperado.

## Ajuste local em um CLI

Pedido de exemplo: “Use o Método Fundido para corrigir a mensagem vazia quando a entrada estiver ausente.”

- Reproduza o cenário com o CLI de teste e registre mensagem e código de saída esperados.
- Faça o ajuste focado. Execute o mesmo comando com entrada ausente e com uma entrada válida.
- Informe o resultado observado e a revisão examinada. Use um handoff se outra pessoa for continuar o trabalho.

## Mudança que afeta dados persistidos

Pedido de exemplo: “Use o Método Fundido para especificar a alteração de estado de um pedido com eventos duplicados.”

- Especifique o evento, as permissões, a resposta, o efeito persistido e o comportamento quando o evento chega novamente.
- Implemente em ambiente de teste. Valide fluxo normal, repetição e falha parcial com dados sintéticos. Confira também a recuperação prevista.
- Para revisão independente, encaminhe a regra e os casos antes do diff. Registre as expectativas, depois envie a versão, o diff e o procedimento. Use os modelos de [entrega e revisão](../.agents/skills/handoff-review/SKILL.md).

## Adaptar a outro projeto

Informe linguagem, comandos de teste, ambientes, contratos e restrições nas instruções do projeto. O [guia de adaptação](06_ADAPTATION_AND_CUSTOMIZATION_GUIDE.md) traz exemplos de configuração.
