# Roteiro de comparação de alternativas

O objetivo do confronto de múltiplas perspectivas não é gerar paralisia, mas sim eliminar premissas ingênuas e over-engineering antes da escrita do código.

---

## O Duelo Intelectual

### Subagente A: `@skeptical-architect` (Voz da Parcimônia e Resiliência)
- **Pergunta Guia:** *"Qual é a maneira mais barata e simples de resolver isso sem adicionar complexidade desnecessária?"*
- **O que examinar:**
  - Procura abstrações prematuras e classes desnecessárias.
  - Questiona se cada novo componente, dado ou dependência é necessário.
  - Considere um caso de uso representativo com entradas, limites e falhas plausíveis.
  - Exige prova empírica de necessidade (YAGNI estrito de Karpathy).

### Subagente B: `@visionary-builder` (Voz da Extensibilidade e Encantamento)
- **Pergunta Guia:** *"Que melhoria técnica ou de usabilidade pode ser demonstrada?"*
- **O que examinar:**
  - Identifica gargalos de usabilidade e falta de acessibilidade WCAG.
  - Considera requisitos futuros já sustentados pelo planejamento do projeto.
  - Quando houver interface, avalia clareza dos estados e consistência com o design do projeto.
  - Indica pontos de extensão somente quando houver consumidores ou necessidades identificados.

---

## Síntese de Conclusão (O Acordo de Engenharia)
Registre as alternativas, a decisão, o motivo e como verificar o resultado:
1. **O que é cortado:** Elimina-se o excesso especulativo apontado pelo Cético.
2. **O que é lapidado:** Mantém-se o padrão de acabamento visual, robustez e contratos claros exigidos pelo Visionário.
3. **O resultado:** Código enxuto, elegante, resiliente e focado no valor real do usuário.
