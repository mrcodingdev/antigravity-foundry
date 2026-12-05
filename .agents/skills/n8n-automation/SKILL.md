---
name: n8n-automation
description: "Planeja, revisa e mantém workflows n8n autorizados. Use para gatilhos, integrações, webhooks, tratamento de falhas e operação de automações."
---

# Automação com n8n

1. Confirme objetivo, gatilho, entrada, saída, destinos, ambiente e responsáveis. Inspecione o workflow existente antes de criar outro. Use os nomes e as capacidades disponíveis na instância do projeto.
2. Registre os nós e contratos afetados, incluindo autenticação, permissões e dados armazenados. Use credenciais configuradas pelo projeto. Ilustre contratos com dados sintéticos e URLs de exemplo.
3. Projete tratamento de entradas inválidas, duplicidade, timeouts e falhas parciais. Defina quando repetir, interromper ou abrir revisão humana. Evite duplicar efeitos externos quando um evento voltar a chegar.
4. Valide em uma cópia ou ambiente de teste com dados sintéticos. Confira o resultado e os efeitos em cada destino. Trate publicação, ativação e execução com efeitos externos conforme a autorização da tarefa.
5. Entregue a revisão exportada quando aplicável, os nós alterados, exemplos seguros, evidências e instruções de recuperação.

**Exemplo.** Um webhook recebe um identificador de pedido e deve registrar uma única notificação. Verifique entrada válida, entrada incompleta, evento repetido e falha do destino. Registre os resultados sem dados pessoais.
