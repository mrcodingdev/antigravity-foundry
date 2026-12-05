# Handoff em duas etapas: evento repetido

Caso ilustrativo com dados fictícios para uma API que recebe solicitações de catálogo. Use a [entrega](entrega.md) e a [revisão](revisao.md) para registrar resultados reais.

## Etapa 1: fixar a expectativa

O implementador envia a regra e o ponto de entrada. Uma chamada válida a `POST /events` registra o identificador recebido. A repetição do mesmo evento mantém uma única linha. A resposta inicial é 201 e a repetição retorna 200 com o mesmo identificador. A base começa vazia e o identificador sintético é `catalog-01`.

O revisor registra o caso: enviar duas vezes a mesma entrada, conferir os dois códigos e consultar a quantidade de linhas na base de teste. Examinar apenas a segunda resposta deixaria passar uma implementação que responde 200 e grava uma duplicata.

## Etapa 2: conferir a versão

O implementador envia base e revisão exatas, diff, procedimento para criar uma base descartável e comando do teste. O revisor confere se o diff corresponde ao estado disponível e executa o caso com dados sintéticos. Registra códigos observados, contagem persistida, resultado e limites. Uma falha ao iniciar a API fica registrada como pendência de ambiente.
