import pandas as pd,streamlit as st
from hill import contrib
st.set_page_config(page_title='Prioridade comercial',layout='wide')
st.title('Quem entra na próxima rodada?')
st.caption('Gustavo Lazzarotto   /   Estudo independente de Revenue Operations')
a,b,c=st.tabs(['Fila comercial','Histórico UCI','Experimento Hillstrom'])
r=pd.read_csv('ranking.csv')
with a:
 st.subheader('UCI   ·   1º de setembro de 2011   ·   90 dias')
 st.write('Recompra observada na fila. O efeito de abordar esses clientes continua desconhecido.')
 cap=st.radio('Capacidade da equipe (%)',[5,10,20],index=1,horizontal=True)
 z=r[(~r.exclui)&(r.data==r.data.max())&(r.capacidade==cap)]
 q=z[z.politica=='Floresta'].iloc[0]
 for col,k,v in zip(st.columns(4),['Vagas','Recompraram na floresta','Diferença sobre RFM','Receita capturada'],[int(q.k),int(q.acertos),f'{q.delta:+}',f'{q.parcela:.1%}']):col.metric(k,v)
 st.dataframe(z[['politica','k','acertos','delta','precisao','lift','captura','GBP','parcela']].rename(columns=dict(politica='Regra',k='Vagas',acertos='Compradores',delta='vs. RFM',precisao='Precisão',captura='Fração dos compradores',parcela='Fração da receita')).round(3),hide_index=True)
 st.download_button('Exportar comparação',z.to_csv(index=False),'comparacao.csv')
 st.subheader('Simulação do ponto de equilíbrio')
 l,m,n=st.columns(3)
 cost=l.number_input('Custo por contato (£)',0.,value=2.)
 margin=m.slider('Margem UCI (%)',0,100,40)
 val=n.number_input('Pedido líquido (£)',1.,value=100.)
 st.write(f'Aumento necessário de {10000*cost/margin/val:.2f} p.p.' if margin else 'Sem margem para financiar contatos.')
with b:
 st.subheader('UCI   ·   Recompradores adicionais identificados sobre RFM')
 ex=st.checkbox('Retirar o maior comprador futuro de cada ciclo')
 t=r[(r.exclui==ex)&(r.capacidade==cap)]
 st.write(f'Capacidade escolhida na fila comercial • {cap}%')
 st.line_chart(t.pivot(index='data',columns='politica',values='delta'))
 st.dataframe(t,hide_index=True)
with c:
 st.subheader('Hillstrom   ·   2008   ·   Gasto em dólares em duas semanas')
 st.write('A corresponde à oferta masculina e B à feminina. Efeitos por atribuição contra nenhum envio, com limites de 95%.')
 st.dataframe(pd.read_csv('bracos.csv').round(5),hide_index=True)
 l,m,n=st.columns(3)
 h=l.selectbox('Limite de envios (%)',[100,50,20,10,5,0])
 cm=m.slider('Margem Hillstrom (%)',0,100,35)/100
 cc=n.number_input('Custo por envio ($)',0.,value=.02)
 w=pd.read_csv('politicas.csv').query('cap==@h').copy()
 w['saldo']=contrib(w.delta,cm,cc,w.fracao)
 w['teto']=cm*w.delta/w.fracao
 st.write('Teste independente de 32 mil clientes. Saldo simulado por elegível e teto por envio. A e B priorizam maior gasto anterior. A personalização mantém a regra treinada a 35% e $0,02.')
 st.dataframe(w[['politica','A','B','valor','delta','li','ls','saldo','teto']].round(4),hide_index=True)
 st.download_button('Exportar cenário',w.to_csv(index=False),'cenario.csv')
