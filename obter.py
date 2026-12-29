from pathlib import Path
import hashlib,subprocess,zipfile,io
import pandas as pd
Path('raw').mkdir(exist_ok=True)
for file,url,key in [
('raw/u.zip','https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip','572e36277c2390fbfde10664750731e0a86f55e33470d91919085f0408e67bfb'),
('raw/h.gz','https://github.com/maks-sh/scikit-uplift-data/releases/download/hillstrom-v1/hillstorm_no_indices.csv.gz','bab6578f60db5d792f1c2372c502f029152a5249cf5ea84390f3b7f885d7234f')]:
 if not Path(file).exists(): subprocess.run(['curl','--retry','3','-fsSL',url,'-o',file],check=True)
 assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==key
f=pd.ExcelFile(io.BytesIO(zipfile.ZipFile('raw/u.zip').read('online_retail_II.xlsx')),engine='calamine')
a,b=[f.parse(i,dtype={'Invoice':str,'StockCode':str}) for i in range(2)]
r=[]
def log(name,d):
 r.append([name,len(d),d.Invoice.nunique(),d['Customer ID'].nunique(),(d.Quantity*d.Price).sum(),(d.Quantity*d.Price).clip(lower=0).sum()])
log('Bruto',pd.concat([a,b]))
log('Sobreposição removida',a[a.Invoice.isin(b.Invoice)])
d=pd.concat([a[~a.Invoice.isin(b.Invoice)],b],ignore_index=True)
log('Único por aba',d)
log('Repetições preservadas',d[d.duplicated()])
for col in ['Quantity','Price']:
 for name,m in [('zero',d[col]==0),('negativo',d[col]<0)]: log(col+name,d[m])
log('Cancelamentos',d[d.Invoice.str.startswith('C')])
d=d[(d.Price>0)&(d.Quantity!=0)]
log('Preço e volume válidos',d)
d=d[d.StockCode.str.match(r'^\d{5}',na=False)]
log('Mercadoria',d)
d=d[d.Invoice.str.startswith('C')==(d.Quantity<0)]
log('Sinal coerente',d)
log('Vendas sem ID',d[d['Customer ID'].isna()&(d.Quantity>0)])
log('Vendas totais',d[d.Quantity>0])
d=d.dropna(subset=['Customer ID']).copy()
log('Identificado',d)
log('Pedidos',d[d.Quantity>0])
log('Créditos',d[d.Quantity<0])
pd.DataFrame(r,columns=['fase','linhas','faturas','clientes','GBP','positivo']).round(3).to_csv('ponte.csv',index=False)
d.columns=['inv','sku','desc','q','t','p','id','pais']
d['v']=d.q*d.p
d=d.sort_values(['t','inv','sku'])
d.to_parquet('raw/u.parquet',index=False)
d.groupby('pais').v.agg(['size','sum']).to_csv('paises.csv')
print(d[(d.t<'2011-03-01')&(d.q>0)].drop_duplicates('inv').groupby('id').t.diff().dt.total_seconds().div(86400).describe(percentiles=[.5,.75,.8,.9]))
