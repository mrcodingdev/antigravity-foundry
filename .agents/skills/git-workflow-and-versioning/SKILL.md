---
name: git-workflow-and-versioning
description: "Organiza mudanças Git, commits, branches, revisões e releases. Use quando a tarefa envolver versionamento, staging, histórico ou publicação."
---

# Fluxo Git e versionamento

- **Antes de editar:** confira a raiz do repositório, a branch ou revisão e o estado dos arquivos relevantes. Identifique mudanças anteriores do usuário. Uma árvore com alterações pode ser a base da tarefa. Se houver sobreposição que impeça uma edição segura, esclareça a situação ou use uma cópia isolada adequada.
- **Durante o trabalho:** siga as convenções do projeto. Agrupe mudanças pelo objetivo. Em trabalho paralelo, coordene a propriedade de arquivos e a integração. Use worktrees quando o isolamento facilitar a verificação.
- **Antes de um commit autorizado:** selecione apenas os arquivos e trechos da tarefa. Revise o diff staged, incluindo arquivos gerados e remoções. Verifique os testes e proteções aplicáveis. Se o projeto adota Conventional Commits, use o tipo e o escopo coerentes com a mudança.
- **Durante uma revisão:** identifique a revisão ou a base local exata. Liste arquivos novos, removidos, renomeados e alterações relevantes que o Git não rastreia. Confirme que a versão testada é a entregue.
- **Em uma release autorizada:** confira destino, versão, compatibilidade, changelog e estado dos checks. Aplique SemVer quando o projeto já tiver esse contrato. Commit local, push, merge, tag e deploy têm efeitos distintos. Faça o que estiver abrangido pelo pedido e pelas regras do projeto.

**Exemplo.** Se há uma alteração anterior num arquivo de configuração, confira os trechos staged antes de registrar somente a correção solicitada. Se os trechos estiverem misturados e a separação não for segura, preserve o trabalho local e descreva o estado.
