# Foundry portátil

Um núcleo de seis skills para levar o mesmo método de trabalho a projetos e agentes diferentes. Cada pacote tem seu próprio `SKILL.md`. O instalador copia somente os pacotes selecionados e inclui as referências necessárias a cada um.

## Instalar em um projeto

Use Python 3.8+ e rode da raiz deste repositório. Substitua `/caminho/do/projeto` pela pasta do projeto onde quer usar as skills.

```sh
python3 scripts/install_core.py --project /caminho/do/projeto --target codex
python3 scripts/install_core.py --project /caminho/do/projeto --target claude-code
```

Escolha o comando do seu agente. O destino padrão no projeto é `.agents/skills/` para Codex e `.claude/skills/` para Claude Code. Em Windows, use `py -3` se for o comando disponível. Confira a descoberta de skills em uma nova sessão do projeto. Para outro agente que aceite pacotes `SKILL.md`, indique o diretório dele com `--skills-dir` no lugar de `--target`, ou copie a pasta inteira de cada skill para o local aceito pelo agente.

O padrão instala as seis skills do núcleo. Use `--skill` para selecionar qualquer pasta do [catálogo](04_SKILLS_CATALOG.md) e repita a opção para combinar pacotes. Por exemplo, para simular e depois instalar Handoff e Qualidade Web:

```sh
python3 scripts/install_core.py --project /caminho/do/projeto --target codex --skill handoff-review --skill web-quality-skills --dry-run
python3 scripts/install_core.py --project /caminho/do/projeto --target codex --skill handoff-review --skill web-quality-skills
```

A simulação mostra uma ação por pacote:

| Ação | Significado |
| --- | --- |
| `install` | A skill está disponível para instalação. |
| `update` | A skill foi instalada pelo Foundry e a cópia local continua intacta. |
| `unchanged` | A cópia local corresponde ao catálogo. |
| `conflict` | A cópia local difere da última instalação verificada ou é uma cópia diferente sem registro. |

A simulação só lê o destino. Na instalação, um conflito bloqueia a seleção inteira. O instalador grava um registro local dentro de cada pacote novo ou atualizado para detectar mudanças futuras. Cópias idênticas instaladas antes desse registro continuam em uso e seguem sem gerenciamento automático. Seus arquivos auxiliares acompanham a skill. Consulte o catálogo para identificar dependências externas e skills complementares.

## Escolher uma skill

| Skill | Quando usar | Entrega |
| --- | --- | --- |
| [Método Fundido](../.agents/skills/metodo-fundido/SKILL.md) | Decidir o esforço de planejamento, implementação e revisão | Processo proporcional e resultado verificado |
| [Especificação](../.agents/skills/spec-driven-development/SKILL.md) | Definir requisitos ou contratos ainda ambíguos | Critérios de aceitação e plano curto |
| [Implementação incremental](../.agents/skills/incremental-implementation/SKILL.md) | Implementar uma mudança que cruza partes do projeto | Incrementos com verificação observável |
| [Contexto progressivo](../.agents/skills/progressive-agent-memory/SKILL.md) | Retomar a tarefa ou preservar decisões | Resumo verificável e próxima ação |
| [Fluxo Git](../.agents/skills/git-workflow-and-versioning/SKILL.md) | Organizar staging, revisão Git ou release | Mudanças no escopo e referência de versão |
| [Handoff e revisão](../.agents/skills/handoff-review/SKILL.md) | Passar o trabalho a outra pessoa ou sessão | Entrega, evidências e parecer rastreável |

Declare convenções de negócio, stack, comandos, restrições, destinos e permissões nas instruções do próprio projeto. Escolha os papéis pela tarefa e pelo acesso disponível. Em uma sessão, basta mencionar a skill e a necessidade. Por exemplo, “Use o Método Fundido para adicionar a opção JSON a este CLI” ou “Use Handoff e revisão para passar esta migração ao revisor, com o cenário de recuperação e os testes pendentes”.

O núcleo reaproveita o [protocolo de handoff praticado no MrStock](https://github.com/mrcodingdev/mrstock-erp/blob/90e6077/docs/handoffs/README.md). O diretório de skills do repositório também dá acesso ao acervo completo.

## Verificar uma mudança no catálogo

Na raiz do Foundry, execute `python3 -m unittest discover -s tests -v`. A suíte confere o catálogo, as referências, os slides, o instalador e o scanner de staging. O [workflow de verificações](../.github/workflows/verify.yml) executa a suíte em Linux e Windows. A próxima validação manual é executar um ajuste simples e um handoff crítico em sessões do Antigravity e do Codex. Instale apenas as skills do cenário em um projeto limpo e registre separadamente a descoberta, a execução e as evidências de aceite.
