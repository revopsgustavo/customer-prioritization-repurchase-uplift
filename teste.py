import pandas as pd
from uci import fila,base
from hill import contrib
d=pd.read_parquet('raw/u.parquet')
c=pd.Timestamp('2011-09-01')
x=base(d,c)
assert len(x)==5224 and x.y.sum()==2236
assert not d.id.isna().any() and (d.inv.str.startswith('C')==(d.q<0)).all()
a=pd.DataFrame({'s':[1,1,1]},index=[3,1,2])
for k in [0,1,3]:assert list(fila(a.sample(frac=1),'s',k).index)==list(range(1,k+1))
try:base(d,c+pd.Timedelta(days=20))
except AssertionError:pass
else:raise RuntimeError()
assert contrib(100,0,.02,.5)<0
z=d.iloc[[0,1]].copy()
z['id']=1
z['t']=[c-pd.Timedelta(days=1),c]
z['inv']=['1','2']
assert base(z,c).iloc[0].y==1 and base(z,c).iloc[0].f==1
print('OK')
pd.testing.assert_frame_equal(x,base(d.sample(frac=1,random_state=44),c))
r=pd.read_csv('ranking.csv')
t=r[(r.data=='2011-09-01')&(~r.exclui)&(r.capacidade==10)].set_index('politica')
assert t.loc['Floresta','acertos']==486 and t.loc['RFM','acertos']==469
h=pd.read_csv('politicas.csv')
assert abs(h[(h.cap==100)&(h.politica=='A')].delta.iloc[0]-.6145584375)<1e-8
assert h[h.cap==0].fracao.sum()==0
print('Ordem e políticas OK')
