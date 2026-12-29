"""Execute python carrossel.py para reproduzir apenas o PDF móvel."""
import pandas as pd
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
r=pd.read_csv('ranking.csv')
z=r[(~r.exclui)&(r.data=='2011-09-01')]
f=z[z.politica=='Floresta'].set_index('capacidade')
t=z[z.capacidade==10].set_index('politica')
a=t.loc['Floresta']
b=t.loc['RFM']
h=pd.read_csv('bracos.csv').set_index('grupo').loc['Mens E-Mail']
p=pd.read_csv('politicas.csv').query('cap==100').set_index('politica').loc['Personalizada']
def num(x):return f'{x:.2f}'.replace('.',',')
c=Canvas('LinkedIn.pdf',pagesize=(600,750),invariant=1)
c.setTitle('Quem priorizar para recompra?')
c.setAuthor('Gustavo Lazzarotto')
navy='#092B39';white='#FBFAF4';green='#006955';mint='#86F3C9'
def txt(y,msg,size,bold=False,color=None,x=39,right=False):
 font='Helvetica-Bold' if bold else 'Helvetica'
 w=stringWidth(msg,font,size)
 assert w<=(x-30 if right else 570-x),msg
 c.setFont(font,size);c.setFillColor(HexColor(color or ink))
 (c.drawRightString if right else c.drawString)(x,750-y,msg)
def rule(y):
 c.setStrokeColor(HexColor(accent));c.setLineWidth(1.5);c.line(39,750-y,561,750-y)
def page(i,tag,src):
 global ink,accent
 dark=i in (1,4)
 ink,accent=(white,mint) if dark else (navy,green)
 c.setFillColor(HexColor(navy if dark else white));c.rect(0,0,600,750,fill=1,stroke=0)
 txt(52,tag,20,True,accent);txt(52,f'0{i} / 05',20,True,accent,561,True);rule(76)
 rule(660);txt(693,src,18);txt(726,'GUSTAVO LAZZAROTTO    /    REVOPS',17,True,accent)
def lines(y,s,size=27,bold=False):
 for row in s.split('|'):
  txt(y,row,size,bold);y+=size*1.16
u='UCI Online Retail II   /   01 set. a 29 nov. 2011   /   GBP'
page(1,'CRM    /    DECISÃO COMERCIAL',u)
lines(149,'Quem entraria na|sua fila de vendas?',51,True)
txt(395,str(a.k),178,True,accent)
txt(450,'vagas para 5.224 clientes',36,True)
lines(535,'Eu testaria a floresta aleatória antes|de trocar a regra atual. A dúvida é|quem só compra se receber contato.',27)
c.showPage()
page(2,'UCI    /    RECOMPRA EM 90 DIAS',u)
lines(144,'A floresta identificou|mais recompradores',43,True)
txt(272,'Compradores identificados em 522 vagas',24)
for i,(label,o) in enumerate([('RFM',b),('Floresta aleatória',a)]):
 y=358+i*90
 txt(y,label,31,True);txt(y,str(o.acertos),57,True,accent,561,True)
rule(482)
txt(545,f'+{a.delta} compradores identificados',34,True,accent)
lines(596,'Eles poderiam comprar mesmo sem|contato. O ganho mede a seleção.',25)
c.showPage()
page(3,'UCI    /    CAPACIDADE DA EQUIPE',u)
lines(141,'Quanto da receita futura|fica na fila?',41,True)
lines(246,'Floresta aleatória • Receita líquida em 90 dias|como fração do total dos clientes elegíveis.',23)
for i,(cap,o) in enumerate(f.iterrows()):
 y=346+i*90
 txt(y,f'{cap}% da carteira',25,True)
 txt(y,num(o.parcela*100)+'%',30,True,accent,561,True)
 for v,color in [(1,'#D4E2DD'),(o.parcela,green)]:
  c.setFillColor(HexColor(color));c.rect(39,750-y-35,522*v,21,stroke=0,fill=1)
lines(603,'Dobrar as vagas de 10% para 20% amplia|a captura em cerca de 13 pontos percentuais.',23)
c.showPage()
page(4,'HILLSTROM    /    EXPERIMENTO','Hillstrom 2008   /   64 mil clientes   /   14 dias   /   USD')
lines(142,'O e-mail aumentou|o gasto médio?',47,True)
txt(345,'+US$ '+num(h.dif),89,True,accent)
lines(404,'por elegível na oferta masculina|contra o grupo sem envio.',29,True)
txt(497,f'Intervalo de 95% de US$ {num(h.li)} a US$ {num(h.ls)}.',23)
rule(532)
assert p.minA<0<p.maxA
lines(581,'No teste separado, personalizar não|mostrou vantagem clara sobre enviar|essa oferta a todos.',24)
c.showPage()
page(5,'UCI    /    PROPOSTA DE PILOTO','Simulação   /   £2 por contato   /   90 dias   /   GBP')
lines(145,'Eu manteria o RFM|até concluir o piloto',45,True)
txt(294,'£1.044',76,True,accent)
txt(341,'para comparar duas filas',30,True)
txt(405,'01    Qual fila vale mais?',28,True,accent)
lines(449,'Sorteie duas carteiras iguais e faça 261|contatos por regra. Compare a contribuição|após custos por cliente elegível.',24)
txt(561,'02    Vale ampliar os contatos?',28,True,accent)
lines(605,'Sorteie contato ou controle por faixa em|outro teste. Exija limite inferior de 95% > 0.',24)
c.showPage();c.save()
