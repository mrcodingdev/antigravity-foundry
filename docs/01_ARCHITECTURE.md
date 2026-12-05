# Arquitetura do Antigravity Foundry

O Foundry reúne instruções versionadas, perfis de agentes e ferramentas locais. A sessão que carrega os perfis determina quais ferramentas estão disponíveis e se há suporte a delegação.

| Parte | Responsabilidade |
| --- | --- |
| Coordenação | Entender o pedido, dimensionar o trabalho, decidir delegação e verificar a entrega. |
| Implementação | Construir incrementos, preservar contratos e registrar evidências. |
| Revisão | Conferir o resultado pelo risco e pelo ponto de entrada normal, com revisão independente quando viável. |

O agente principal pode implementar. Ao trabalhar com vários responsáveis, coordene um escritor por arquivo por rodada e passe a referência da revisão, o diff e os testes pelo [handoff](../.agents/skills/handoff-review/SKILL.md).

As regras locais complementam as [skills](04_SKILLS_CATALOG.md). Use a [matriz](03_AGENT_MATRIX.md) para identificar perfis úteis e a [esteira](02_THE_GATED_SDLC.md) para dimensionar as verificações.
