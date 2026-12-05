# Padrões de teste

Use o runner, as fixtures e as convenções do projeto. Escolha a fronteira que demonstra a regra com o menor custo:

| Fronteira | Teste | Exemplo |
| --- | --- | --- |
| Função | Entrada, saída e casos de borda determinísticos | Uma função retorna zero para uma lista vazia. |
| CLI | Processo real, stdout, stderr e código de saída | A opção JSON preserva a saída padrão sem a opção. |
| API e dados | Solicitação normal, resposta e estado persistido | Um evento repetido gera o mesmo resultado sem duplicar o registro. |
| Interface | Interação do usuário e estado visível | O filtro acessível por teclado mostra o estado vazio e permite limpar a consulta. |

Prepare dados independentes, execute a ação e confira uma asserção de comportamento. Para regressões, observe a falha pela razão esperada antes de corrigir. Isole rede, relógio ou efeitos externos quando a dependência não fizer parte do contrato examinado.
