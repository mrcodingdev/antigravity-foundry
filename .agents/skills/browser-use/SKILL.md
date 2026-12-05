---
name: browser-use
description: "Valida fluxos web autorizados com as ferramentas de navegador disponíveis. Use para testes de interface, acessibilidade, regressões visuais e verificação ponta a ponta."
sources:
  - "https://github.com/browser-use/browser-use"
---

# Validação no navegador

1. Identifique o ambiente, dados de teste, ponto de entrada e resultado esperado. Use uma conta e um ambiente adequados quando o fluxo exigir autenticação.
2. Execute o caminho normal da tarefa. Inspecione estados de carregamento, erro e sucesso, usando seletores semânticos quando houver uma suíte automatizada.
3. Confira teclado, foco, leitura dos estados e comportamento nas dimensões relevantes. Em correções visuais, repita o mesmo cenário antes e depois.
4. Registre navegador, tamanho da janela, entrada, resultado e limitações. Em ações com efeitos externos, siga a autorização do projeto.

Consulte [padrões Playwright](references/playwright-patterns.md) quando a suíte usar Playwright.
