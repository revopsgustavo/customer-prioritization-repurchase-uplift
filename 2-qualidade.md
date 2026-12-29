# Parecer independente 2 • Engenharia e qualidade

Síntese do parecer do agente qa. Aprovado após reteste de 03e09527be6ac12da511c5aadba4de65eb2e3ae4.

No clone limpo de b2a9a00e975fdc34438e2afbf9a1d4678f89236a, instalou as dependências em ambiente virtual Python 3.12 e executou obter.py, uci.py, hill.py e teste.py. Os CSV reproduzidos coincidiram integralmente com os versionados.

Embaralhar transações alterava a regularidade de 2.573 clientes na data final. Com a ordenação corrigida, atributos e alvos ficaram exatamente iguais nas seis datas. Entre commits, acertos, tamanho da fila e receita capturada permaneceram iguais. A maior diferença de AP foi 0,00000110.

O teste revisado passou. Cobriu compra no corte, futuro incompleto, ausência de ID, cancelamentos, empates, capacidade zero e total. Crédito isolado de £5 produziu alvo zero e líquido de −£5.

Chromium abriu o Streamlit e baixou comparacao.csv com sete políticas a 20% e cenario.csv com quatro políticas sobre 32 mil elegíveis. AppTest confirmou 261 vagas a 5%, exclusão do maior comprador e saldo não positivo com margem zero. Captura via CHROMIUM funcionou.

Abriu o PPTX de 11 slides e renderizou 11 páginas da apresentação, nove do LinkedIn e duas do resumo nas duas versões.

Usou brutos em cache com checksum validado. Reprodução integral na primeira versão. Na revisão, retestou as correções e comparou resultados versionados. Sem testar download externo, clone remoto ou limite físico de 8 GB.
