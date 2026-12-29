import numpy as np,pandas as pd
from sklearn.ensemble import RandomForestClassifier,HistGradientBoostingClassifier,RandomForestRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import average_precision_score,brier_score_loss
D=pd.Timedelta(days=90)
def base(d,c):
 assert c+D<=pd.Timestamp('2011-12-09')
 a=d[d.t<c].sort_values(['t','inv','sku','q','v'])
 b=d[(d.t>=c)&(d.t<c+D)].sort_values(['t','inv','sku','q','v'])
 s=a[a.q>0]
 g=s.groupby('id')
 x=g.agg(f=('inv','nunique'),m=('v','sum'),mix=('sku','nunique'))
 x['r']=(c-g.t.max()).dt.days
 x['idade']=(c-g.t.min()).dt.days
 x['ticket']=x.m/x.f
 x['desvio']=s.drop_duplicates(['id','inv']).groupby('id').t.diff().dt.total_seconds().div(86400).groupby(s.drop_duplicates(['id','inv']).id).std()
 x['credito']=-a[a.q<0].groupby('id').v.sum()
 x['ult']=a[a.t>=c-D].groupby('id').v.sum()
 x['anterior']=a[(a.t>=c-2*D)&(a.t<c-D)].groupby('id').v.sum()
 x=x.fillna(0)
 x['tendencia']=x.ult-x.anterior
 x['y']=x.index.isin(b[b.q>0].id).astype(int)
 x['v']=b.groupby('id').v.sum().reindex(x.index,fill_value=0)
 return x
def fila(x,p,k):
 return x.sort_index().sort_values(p,ascending=False,kind='stable').head(k)
def run():
 d=pd.read_parquet('raw/u.parquet')
 dates=pd.date_range('2010-06-01','2011-09-01',freq='3MS')
 frames={c:base(d,c) for c in dates}
 rows=[]; errors=[]; dif=[]; seg=[]
 for c in dates[2:]:
  t=pd.concat([v for h,v in frames.items() if h+D<=c])
  x=frames[c].copy()
  F=list(x.columns[:-2])
  x['Recência']=-x.r
  x['RFM']=x.f.rank()+x.m.rank()-x.r.rank()
  prob=['Logística','Floresta','Boosting']
  for p,model in zip(prob,[make_pipeline(StandardScaler(),LogisticRegression()),RandomForestClassifier(n_estimators=120,min_samples_leaf=25,random_state=42),HistGradientBoostingClassifier(max_iter=60,max_leaf_nodes=8,early_stopping=False,random_state=42)]):
   x[p]=model.fit(t[F],t.y).predict_proba(x[F])[:,1]
  x['Histórico']=x.ult
  x['Valor']=RandomForestRegressor(n_estimators=100,min_samples_leaf=12,random_state=42).fit(t[F],t.v).predict(x[F])
  for p in ['Valor','Histórico']:
   e=x[p]-x.v
   errors.append([c.date(),p,e.abs().mean(),e.sum(),e[x.m>=x.m.quantile(.95)].abs().mean()])
  for exc in [False,True]:
   z=x.drop(x.v.idxmax()) if exc else x
   for cap in [5,10,20]:
    k=len(z)*cap//100
    ref=fila(z,'RFM',k)
    for p in ['Recência','RFM',*prob,'Histórico','Valor']:
     q=fila(z,p,k)
     rows.append([c.date(),exc,cap,p,len(z),k,z.y.sum(),q.y.sum(),q.y.sum()-ref.y.sum(),q.y.mean(),q.y.mean()/z.y.mean(),q.y.sum()/z.y.sum(),q.v.sum(),z.v.sum(),q.v.sum()/z.v.sum(),average_precision_score(z.y,z[p]),brier_score_loss(z.y,z[p]) if p in prob else None])
     if not exc and cap==10:
      for name,m in [('única',z.f==1),('inativo',z.r>=180),('frequente',z.f>=5)]:
       seg.append([c.date(),p,name,m.loc[q.index].sum(),q.y[m].sum(),q.y[m].sum()-ref.y[m].sum()])
      dif.append(pd.DataFrame({'p':p,'delta':z.y*(z.index.isin(q.index).astype(int)-z.index.isin(ref.index).astype(int))}))
  print(c,len(x),x.v.max()/x.v.sum(),x.v.nlargest(int(.01*len(x))).sum()/x.v.sum())
 pd.DataFrame(rows,columns='data exclui capacidade politica n k compradores acertos delta precisao lift captura GBP total parcela AP Brier'.split()).to_csv('ranking.csv',index=False)
 pd.DataFrame(errors,columns='data politica MAE vies MAE_top5'.split()).to_csv('erros.csv',index=False)
 pd.DataFrame(seg,columns='data politica segmento fila acertos delta'.split()).to_csv('segmentos.csv',index=False)
 pd.concat(dif).groupby(['p','id']).delta.sum().groupby(level=0).agg(['sum',lambda a:a.std()*np.sqrt(len(a))]).to_csv('clusters.csv')
 q=fila(x,'Floresta',len(x)//10)
 print('comuns valor',q.index.isin(fila(x,'Valor',len(q)).index).sum())
 q=q.copy()
 q['motivo']=q.f.astype(str)+' pedidos, última compra há '+q.r.astype(str)+' dias'
 q['demo']=['D%04d'%i for i in range(1,len(q)+1)]
 q[['demo','motivo']].to_csv('fila.csv',index=False)
if __name__=='__main__':run()
