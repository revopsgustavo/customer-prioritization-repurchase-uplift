import pandas as pd,json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
r=pd.read_csv('ranking.csv')
z=r[(~r.exclui)&(r.data=='2011-09-01')]
t=z[z.capacidade==10].set_index('politica')
f=t.loc['Floresta']; v=t.loc['Valor']; b=t.loc['RFM']
h=pd.read_csv('politicas.csv').query('cap==100').set_index('politica')
a=h.loc['A']; p=h.loc['Personalizada']
def fmt(n):return f'{n:.2f}'.replace('.',',')
U='UCI Online Retail II    /    GBP    /    01 set. a 29 nov. 2011    /    ranking.csv'
H='Hillstrom 2008    /    USD    /    14 dias    /    politicas.csv'
s=[
['Quem priorizar para recompra?',f'Teste a floresta aleatória nas {f.k} vagas',f'Entre {f.n} clientes, a floresta identificou {f.acertos} que voltaram a comprar em 90 dias. O RFM encontrou {b.acertos}.','Antes de ampliar a verba, meça quantos só compram por causa do contato.',U],
['A vantagem aparece nos quatro ciclos',f'+{f.delta} recompradores no último teste','Em dezembro, março e junho, a floresta encontrou mais 6, 2 e 15 compradores que o RFM. Em setembro, empatou com o boosting.','Sem o maior comprador, a vantagem chega a 18. O ganho acumulado de 40 tem intervalo aproximado de 95% de −17 a +97. Mantenha o RFM até o piloto.',U],
['Mais vagas ampliam a captura de receita','Fração do valor líquido futuro (%)','A floresta encontra 255 compradores em 261 vagas e 886 em 1.044.','Cada percentual no eixo representa a parcela da carteira que entra na fila.',U],
['A fila muda quando a prioridade é valor',f'{fmt(100*v.parcela)}% da receita em 522 vagas',f'A fila por valor encontrou {v.acertos} compradores. A floresta de recompra capturou {fmt(100*f.parcela)}% da receita. As duas filas têm 377 nomes em comum.','O modelo de valor subestimou o total em £852 mil. Use a ordem como referência e evite comprometer orçamento com a previsão.',U],
['Quanto precisa mudar para pagar a ação?','5 pontos percentuais','Com £2 por abordagem, margem de 40% e pedido líquido de £100, cada 100 contatos precisam trazer cinco pedidos extras.','Se o custo dobrar, o mínimo sobe para 10 pontos. A UCI não registra quem recebeu campanha. Esses valores são hipóteses.',U],
['O e-mail elevou o gasto médio no experimento','US$ 0,77 a mais por elegível','Na amostra completa, a oferta masculina elevou o gasto médio de US$ 0,65 para US$ 1,42. O intervalo de 95% para o ganho vai de US$ 0,49 a US$ 1,05.','A oferta feminina acrescentou US$ 0,42 em média. Os 64 mil clientes foram sorteados entre as duas ofertas e o controle.',H.replace('politicas','bracos')],
['Personalizar ainda exige evidência',f'US$ {fmt(a.saldo)} por elegível com a oferta masculina',f'Com 35% de margem e US$ 0,02 por envio, o saldo em 32 mil clientes foi zero sem envio, US$ {fmt(h.loc["B"].saldo)} com a oferta feminina e US$ {fmt(p.saldo)} ao personalizar para 94,36%.',f'A diferença de gasto entre personalizar e enviar a oferta masculina a todos foi US$ {fmt(p.vsA)}. O intervalo de 95% vai de {fmt(p.minA)} a {fmt(p.maxA)} dólar.',H],
['O orçamento muda a regra de envio',f'Teto de US$ 0,21 em centavos inteiros', 'No teste de 32 mil clientes, a oferta masculina para todos admite US$ 0,215 por envio a 35% de margem. Pelo limite inferior, use até US$ 0,085.','A US$ 0,02 por envio e limite de 20%, a oferta feminina aos maiores compradores teve o maior saldo estimado, US$ 0,09 por elegível. Repita o teste antes de escolher.',H],
['Aprove um piloto com orçamento igual','261 contatos por estratégia','Divida os 5.224 elegíveis por sorteio entre floresta e RFM. Em cada metade, aborde os 261 primeiros. Compare a contribuição após custos por elegível em 90 dias.','Em outro teste, sorteie contato ou controle por faixa. Exija limite inferior de 95% positivo contra o controle para escalar e contra o RFM para trocar de regra.',U.replace('ranking.csv','proposta de piloto')],
['Apêndice   /   O que a fila mede','90 dias de acompanhamento','O intervalo mediano entre pedidos foi 22 dias e o percentil 90 foi 105 dias no desenvolvimento. O trimestre cobre a maioria dos retornos observados.','Entram todos com pedido identificado anterior ao corte. Créditos reduzem o valor na data de registro e preservam o evento de compra.',U],
['Apêndice   /   Como medir o efeito','Cada cliente conta no seu grupo','O experimento sorteou um terço para cada opção. A avaliação das regras usa metade da base, separada por braço antes do treino.','Para cada regra, triplique o gasto de quem recebeu a opção indicada e atribua zero aos demais. Tire a média de todos e compare com o controle.',H]]
json.dump([s,[{'name':i,'values':[round(x*100,1) for x in z[z.politica==i].parcela]} for i in ['RFM','Floresta','Valor']]],open('raw/slides.json','w'))
import carrossel
for name in ['Resumo']:
 mobile=name=='LinkedIn'
 c=Canvas(name+'.pdf',pagesize=(540,720) if mobile else (595,842))
 for group in ([[i] for i in range(9)] if mobile else [[0,1,3,4],[5,6,7,8]]):
  y=665 if mobile else 800
  def line(msg,size,bold=False):
   global y
   font='Helvetica-Bold' if bold else 'Helvetica'
   c.setFillColorRGB(*((.02,.39,.34) if bold else (.06,.16,.23)))
   c.setFont(font,size)
   for row in simpleSplit(msg,font,size,465 if mobile else 520):
    c.drawString(36,y,row);y-=size*1.24
   y-=12 if mobile else 5
  line('GUSTAVO LAZZAROTTO    /    REVENUE OPERATIONS',13,True)
  for i in group:
   title,key,body,note,source=s[i]
   line(title,27 if mobile else 16,True)
   line(key,24 if mobile else 13,True)
   line(body,20 if mobile else 11)
   line(note,20 if mobile else 11)
   line(source,12 if mobile else 9,True)
   y-=10
  assert y>0,y
  c.showPage()
 c.save()
from pathlib import Path
path=Path('README.md')
md=path.read_text()
table=['|Regra|Vagas|Recompras|vs. RFM|% compradores|% líquido|','|---|---:|---:|---:|---:|---:|']
for i,o in t.iterrows():table.append(f'|{i}|{o.k}|{o.acertos}|{o.delta}|{fmt(100*o.captura)}|{fmt(100*o.parcela)}|')
path.write_text(md.split('<!-- tabela -->')[0]+'<!-- tabela -->\n\n'+'\n'.join(table)+'\n\n## 2.'+md.split('## 2.')[1])
