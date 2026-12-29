# Parecer independente 1 • Dados e inferência

Síntese do parecer do agente auditoria sobre b2a9a00e975fdc34438e2afbf9a1d4678f89236a. Aprovado com ressalvas metodológicas. Código próprio sem importar módulos do projeto.

|Indicador|Divulgado|Recalculado|
|---|---:|---:|
|Bruto identificado GBP|17.124.926,23|17.124.926,23|
|Créditos GBP|−713.009,65|−713.009,65|
|Líquido GBP|16.411.916,58|16.411.916,58|
|Recompradores em 90 dias desde 01/09/11|2.236/5.224|2.236/5.224|
|RFM em 522 vagas|469|469|
|Floresta em 522 vagas|486|486|
|Líquido da floresta GBP|1.498.217,01|1.498.217,01|
|Hillstrom A menos controle completo|0,76982716|0,76982716|
|Valor IPW A universal em 32 mil|1,27930781|1,27930781|
|Incremento IPW|0,61455844|0,61455844|

Tolerâncias de zero cliente, £0,01 e 0,00000001 de gasto. Os 19 clientes com saldo negativo sem recompra permanecem na avaliação. Não encontrou vazamento. Ganhos de 6, 2 e 15 no desenvolvimento e 17 no teste justificam experimentar. Não demonstram vendas adicionais. A personalização não supera A de forma conclusiva.

Reconstrução a partir do Parquet, preço × quantidade, atributos e ajuste da floresta. Inspeção do código das abas sem reextrair Excel. O commit não comprova a cronologia das escolhas humanas. Usar frequências observadas no teste dá 0,615227 de incremento para A universal, sem mudar decisão. A não lidera todas as capacidades. Solicitada comparação com outras referências.

## Reteste aprovado • 03e09527be6ac12da511c5aadba4de65eb2e3ae4

A ordenação preservou acertos e receitas. Variação máxima de AP de 0,00000110 sem impacto. O agente conferiu valores contra B e tetos com erro inferior a 10⁻¹⁴. Recalculou dos brutos o IC95% de A menos B universal de −0,362928 a 0,521875. Personalização contra B também inconclusiva, diferença 0,195860 com intervalo de −0,177919 a 0,569638. Ressalvas iniciais mantidas.
