# Antigravity Foundry

[English](README.md)

O Antigravity Foundry é um acervo de skills, perfis de agentes e modelos de engenharia que nasceu para organizar o trabalho no Google Antigravity. O Método Fundido ajuda a transformar pedidos em entregas verificáveis, com especificação e revisão proporcionais ao risco.

## Comece

1. Clone o repositório e escolha uma skill no [catálogo](docs/04_SKILLS_CATALOG.md).
2. Copie a pasta inteira da skill para o diretório que seu agente lê. No Antigravity, use `.agents/skills/` no projeto. O [guia do núcleo portátil](docs/PORTABLE_FOUNDRY.md) explica a instalação por seleção para Codex, Claude Code e destinos personalizados.
3. Abra uma sessão de projeto e mencione a skill junto do pedido. Exemplo: “Use o Método Fundido para acrescentar uma opção JSON ao meu CLI. Preserve a saída atual por padrão e verifique os dois formatos.”

As skills usam `SKILL.md` e podem trazer referências e scripts. Confira as dependências de cada pacote. Os perfis de [workers e revisores](docs/03_AGENT_MATRIX.md) são instruções que dependem do suporte a agentes do ambiente.

## O que está disponível

- [Catálogo de 43 skills](docs/04_SKILLS_CATALOG.md), com núcleo, engenharia, interface, pesquisa e ferramentas especializadas sob demanda.
- [Método Fundido](.agents/skills/metodo-fundido/SKILL.md) e [Handoff e revisão](.agents/skills/handoff-review/SKILL.md).
- [Modelos](templates/) de plano, critérios de aceite, decisão arquitetural e relatório de entrega.
- [Tutoriais](docs/08_STEP_BY_STEP_TUTORIALS.md) e [guia de adaptação](docs/06_ADAPTATION_AND_CUSTOMIZATION_GUIDE.md).
- [Referências de origem](docs/00_FOUNDATIONAL_REFERENCES.md) e [história do projeto](docs/07_THE_FOUNDRY_JOURNEY_AND_MANIFESTO.md).

## Scanner local de segredos

Na raiz de um clone do Foundry, rode `bash install.sh` (Linux/macOS) ou `.\install.ps1` (PowerShell). É preciso Git e Python 3.8+. O instalador configura o hook de pré-commit do clone e preserva hooks personalizados. Para executar a verificação do staging sob demanda, use `python3 .agents/scripts/pre_commit_secrets_shield.py`.

O coletor de métricas de sessões continua disponível como [script independente](.agents/scripts/session_metrics_collector.py) para quem tem logs locais do Antigravity.

[Licença do Foundry (MIT)](LICENSE). Os [exemplos Morph do OfficeCLI](.agents/skills/morph-ppt/reference/styles/INDEX.md) mantêm a licença Apache 2.0 da origem.
