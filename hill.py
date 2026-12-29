import numpy as np,pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
def contrib(delta,m,c,f):return delta*m-c*f
def run():
 d=pd.read_csv('raw/h.gz')
 arms=['No E-Mail','Mens E-Mail','Womens E-Mail']
 assert set(d.segment)==set(arms) and len(d)==64000
 b=d[d.segment==arms[0]]
 rows=[]
 for a in arms:
  z=d[d.segment==a]
  row=[a,len(z)]
  for y in ['conversion','spend']:
   eff=z[y].mean()-b[y].mean()
   err=1.96*np.sqrt(z[y].var()/len(z)+b[y].var()/len(b)) if a!=arms[0] else 0
   row.extend([z[y].mean(),eff,eff-err,eff+err])
  rows.append(row)
 pd.DataFrame(rows,columns='grupo n conversao dif_conv li_c ls_c gasto dif li ls'.split()).to_csv('bracos.csv',index=False)
 tr,h=train_test_split(d,test_size=.5,stratify=d.segment,random_state=42)
 F=['history','recency','mens','womens','newbie']
 def fit(a):
  z=tr[tr.segment==a]
  return RandomForestRegressor(n_estimators=80,min_samples_leaf=450,random_state=42).fit(z[F],z.spend).predict(h[F])
 pred=np.array(list(map(fit,arms)))
 gain=pred[1:]-pred[0]
 ix=h.segment.map(dict(zip(arms,range(3)))).values
 def score(p):return 3*h.spend.values*(ix==p)
 out=[]
 for cap in [0,5,10,20,50,100]:
  k=len(h)*cap//100
  hist=h.history.rank(method='first',ascending=False).values<=k
  best=gain.argmax(axis=0)+1
  mask=pd.Series(gain.max(axis=0)).rank(method='first',ascending=False).values<=k
  policies={'Nenhum':np.zeros(len(h),int),'A':hist.astype(int),'B':2*hist,'Personalizada':best*mask*(gain.max(axis=0)>.02/.35)}
  for name,p in policies.items():
   f=(p!=0).mean()
   v=score(p); diff=v-score(0); e=diff.mean()
   # Referência A definida antes da avaliação
   paired=v-score(policies['A'])
   se=lambda t:1.96*t.std(ddof=1)/np.sqrt(len(h))
   pb=v-score(policies["B"])
   out.append([cap,name,len(h),f,(p==1).sum(),(p==2).sum(),v.mean(),e,e-se(diff),e+se(diff),paired.mean(),paired.mean()-se(paired),paired.mean()+se(paired),contrib(e,.35,.02,f),.35*e/f if f else None,pb.mean(),pb.mean()-se(pb),pb.mean()+se(pb)])
 pd.DataFrame(out,columns='cap politica n fracao A B valor delta li ls vsA minA maxA saldo teto vsB minB maxB'.split()).to_csv('politicas.csv',index=False)
if __name__=='__main__':run()
