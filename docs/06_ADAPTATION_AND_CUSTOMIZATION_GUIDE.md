# Guia de adaptação

## Instale por necessidade

Consulte o [catálogo](04_SKILLS_CATALOG.md) e copie cada skill inteira para o local que seu cliente lê. Use o [guia portátil](PORTABLE_FOUNDRY.md) para instalar uma seleção do núcleo. As especialidades indicam as ferramentas que precisam estar disponíveis.

## Registre as convenções do projeto

Inclua apenas informações que mudem como o trabalho deve ser feito:

- **Domínio e contratos.** Vocabulário, comportamento, consumidores, dados e autorizações.
- **Stack e testes.** Framework, versões, ponto de entrada, comandos e ambientes. Por exemplo, um CLI pode verificar saída e código de retorno. Uma biblioteca pode executar a suíte de contratos de sua API pública.
- **Interface e conteúdo.** Componentes, tokens, idiomas, audiência, critérios de acessibilidade e estados relevantes.
- **Operação.** Limites de publicação, fontes autorizadas de configuração, medidas de desempenho acordadas e recuperação.

## Adapte perfis e regras

Escolha os [perfis](03_AGENT_MATRIX.md) conforme a tarefa e a capacidade do cliente. Ajuste o que cada perfil verifica ao escopo real. As [regras de referência](../.agents/rules/) complementam as convenções do projeto. Em um handoff, destaque critérios, arquivos, versão e evidências relevantes.

## Adicione uma skill de domínio

Crie um pacote separado quando houver uma tarefa recorrente com regras próprias. Dê ao `SKILL.md` um nome, uma descrição com o cenário de uso e um procedimento verificável. Inclua referências e exemplos sintéticos na própria pasta. Declare requisitos externos e deixe URLs operacionais, identificadores privados e credenciais na configuração do projeto.

## Verifique a adaptação

Teste pelo ponto de entrada normal da tarefa e registre o resultado, o ambiente e as limitações. Em mudanças críticas, use [Handoff e revisão](../.agents/skills/handoff-review/SKILL.md) para uma verificação independente quando viável.
