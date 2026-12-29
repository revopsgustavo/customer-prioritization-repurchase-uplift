# Quem merece uma vaga na fila comercial?

**Estudo independente de Gustavo Lazzarotto.** Testaria a floresta aleatória nas 522 vagas de setembro de 2011. Ela identificou 486 recompradores contra 469 do RFM. No experimento separado de Hillstrom, enviar a oferta masculina a todos aumentou o gasto médio sobre o controle. A personalização ainda não demonstrou vantagem segura.

[Apresentação](Decisao.pdf) · [PowerPoint](Decisao.pptx) · [Resumo](Resumo.pdf) · [Fila fictícia](fila.csv) · [Leitura móvel](LinkedIn.pdf)

![Painel em execução](painel.png)

## 1. Negócio e decisão

A equipe comporta 10% da carteira por hipótese. Em 01/09/2011, dos 5.224 clientes elegíveis da UCI, 2.236 voltaram até 29/11 inclusive. A receita líquida observável de todos os elegíveis foi £2.622.665. A fila concentra parte dessa receita, sem atribuição ao contato.

<!-- tabela -->

|Regra|Vagas|Recompras|vs. RFM|% compradores|% líquido|
|---|---:|---:|---:|---:|---:|
|Recência|522|397|-72|17,75|40,20|
|RFM|522|469|0|20,97|56,56|
|Logística|522|474|5|21,20|56,69|
|Floresta|522|486|17|21,74|57,13|
|Boosting|522|486|17|21,74|57,31|
|Histórico|522|443|-26|19,81|56,37|
|Valor|522|468|-1|20,93|59,63|

## 2. Entendimento das fontes

Extração de 29/12/2026. URLs de arquivo e SHA-256 em [obter.py](obter.py). Daqing Chen, [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), DOI 10.24432/C5CG6D, CC BY 4.0, dados transformados neste estudo. Varejo britânico de presentes com atacadistas, 01/12/2009 a 09/12/2011. Dezembro final incompleto. O início da relação pode anteceder o arquivo. Primeira compra significa primeira observada. O Reino Unido soma £13,71 milhões dos £16,41 milhões líquidos identificados [por país](paises.csv). Países menores não têm a mesma representatividade.

[Kevin Hillstrom, MineThatData](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html), desafio de março de 2008. CSV original indisponível na coleta, cópia scikit-uplift-data. Dólares conforme dicionário, USD assumido pelo contexto. Data exata do envio não informada. Não redistribuímos microdados. A licença do código é MIT, exclusiva para o código. Nenhuma junção ou transferência entre estudos.

## 3. Preparação

[Ponte de valores](ponte.csv) mostra saldos e diagnósticos que se sobrepõem. Do Excel com duas abas preservamos a segunda versão de faturas comuns. Linhas repetidas na mesma aba podem ser legítimas. A coluna positivo soma produtos quantidade × preço acima de zero antes da limpeza. Excluímos preço não positivo, volume zero e códigos sem cinco dígitos iniciais como aproximação para fretes e ajustes. Pedidos são faturas distintas positivas sem C. Créditos são linhas negativas com C, sem pareamento forçado. Bruto menos créditos absolutos na data do lançamento define líquido observável. Dos £19,70 milhões brutos em mercadorias, £2,57 milhões não têm ID e ficam fora da decisão.

## 4. Modelagem

[uci.py](uci.py) usa todos os clientes com pedido anterior à meia-noite do corte. Um novo pedido em [corte, corte + 90 dias) define recompra mesmo com devolução posterior. Nos 17.049 intervalos observados antes de março de 2011, mediana 21,8 dias e P90 105 dias sustentam a janela trimestral. Treino expansivo desde junho de 2010, apenas rótulos maduros. Validação em dezembro de 2010, março e junho de 2011. Setembro reservado para teste. Configurações fixas sem busca nem recalibração. A floresta ganha 23 acertos acumulados no desenvolvimento contra 20 do boosting. Ranking decrescente com ID crescente nos empates e vagas arredondadas para baixo. RFM soma postos de frequência e bruto menos posto de recência. ID apenas para desempate.

[ranking.csv](ranking.csv) informa acertos/k como precisão, precisão sobre taxa-base como lift, captura de compradores e parcela de receita líquida. AP resume precisão e revocação e Brier mede erro quadrático de probabilidade. [Segmentos](segmentos.csv) podem se sobrepor. Nenhuma compra única ou inatividade de 180 dias entrou na floresta final. Clientes com cinco pedidos ou mais explicaram 3 dos 17 acertos adicionais. O maior comprador responde por 4,49% do líquido e o 1% superior por 36,62%. A exclusão é diagnóstico posterior. [Clusters](clusters.csv) soma diferenças por cliente nos quatro ciclos e estima erro padrão pela dispersão entre clientes vezes raiz de N. Ganho de 40 com erro padrão 29,2 inclui zero a 95% e não cobre choques de calendário.

[Erros](erros.csv) compara regressão direta do líquido futuro com os 90 dias anteriores. Permite créditos sem compra. MAE em libras, viés total previsto menos observado e MAE no topo de 5% por bruto passado. A fila por valor troca 145 nomes da floresta. É preferível para cobertura financeira, com risco de subestimar grandes contas.

## 5. Avaliação experimental

[hill.py](hill.py) usa clientes com compra nos últimos 12 meses. [Braços](bracos.csv) por atribuição original, A masculina, B feminina, controle sem mensagem. Visita ao site, compra e gasto nas duas semanas seguintes são desfechos. Intervalos normais de 95% para diferenças de médias com variâncias independentes. [Políticas](politicas.csv) usa teste estratificado de 50%. Cada floresta por braço estima gasto por histórico, recência, categorias e cliente novo. Escolha o maior ganho previsto acima de custo/margem e limite as vagas. A e B seguem gasto histórico decrescente, empates por ordem no teste. Valor é a média de gasto vezes indicador de concordância dividido por 1/3. Delta contra controle, vsA e vsB usam diferenças pareadas e erro padrão da média. Intervalos pontuais exploratórios sem ajuste de múltiplas comparações. Saldo por elegível = margem × delta menos fração enviada × custo. Teto por envio = margem × delta / fração. Não extrapolar o efeito de 2008 à carteira britânica.

## 6. Implantação

Congele versão, opt-in, supressões, equipe e custos antes do sorteio. Para medir contato, sorteie metade dentro de cada decil priorizado e compare contribuição líquida por sorteado em 90 dias. Para comparar políticas, sorteie duas carteiras iguais e aplique o mesmo orçamento em cada uma conforme slide 9. Dimensione repetições antes do piloto pela variância local e efeito mínimo, preserve o grupo por cliente e monitore descadastros. Aumento mínimo em pontos = 100 × custo / (margem decimal × valor líquido incremental), um pedido por nova conversão. Com £2 e £100, margens de 20%, 40% e 50% exigem 10, 5 e 4 pontos. Escale só com limite inferior de contribuição incremental positivo.

### Reprodução em Linux, Python 3.12 e curl

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python obter.py
    OMP_NUM_THREADS=1 python uci.py
    python hill.py
    python teste.py
    streamlit run app.py

Para captura opcional, execute playwright install chromium e abra o app na porta 8531 antes de python foto.py. A variável CHROMIUM permite indicar outro executável.

O painel também abre apenas com os CSV versionados. Para refazer os documentos use python materiais.py, Node com @oai/artifact-tool 2.8.268, node deck.mjs e soffice --headless --convert-to pdf Decisao.pptx. Textos editoriais se referem à extração congelada e exigem revisão em outra safra.

### Leitura financeira e rastreabilidade

Em politicas.csv, cap=100, a regra simples A rende US$ 0,61456 adicionais por elegível na metade de teste. A margem de 35% admite até US$ 0,215095 por envio, ou US$ 0,21 em centavos inteiros. A personalização tem vantagem estimada de US$ 0,11639 em gasto sobre A, IC95% de −0,13445 a +0,36723. Em cap=20 a regra B lidera entre as simples e o diferencial da personalização sobre B é −0,11212, IC95% de −0,39370 a +0,16946. A comparação entre líderes escolhidos no teste é exploratória. Os resultados experimentais completos em bracos.csv e os resultados da metade de teste respondem a perguntas diferentes.

O comando python obter.py imprime a distribuição de intervalos e python uci.py imprime a concentração e o cruzamento das filas por objetivo. O painel lê ranking.csv, bracos.csv e politicas.csv. A apresentação e o resumo usam materiais.py e o gráfico é gerado em deck.mjs. A comparação principal usa exclui=False, capacidade=10 e a data final de ranking.csv. O primeiro teste operacional deve manter o RFM até comprovar superioridade. A £2 por abordagem, reservar £1.044 para a comparação de 522 contatos, sujeito ao dimensionamento amostral. O teste de contato exige orçamento próprio.
