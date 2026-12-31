import pandas as pd,numpy as np,math,statistics,zipfile,sys
from pathlib import Path
if not __debug__:
 raise SystemExit("Execute sem -O ou -OO para preservar as verificações")
if sys.argv[1:] not in ([], ['--diario']):
 raise SystemExit("Uso: python conferir.py [--diario]")
d=pd.read_csv('previsoes.csv.gz',parse_dates=['data'])
if (d.empty or d.isna().any().any() or
    not d[['y','estado']].isin([0,1]).all().all() or
    not d[['base','novo','sazonal']].apply(lambda v: v.between(0,1)).all().all()):
 raise ValueError("Dados ausentes ou fora do domínio")
assert not d.duplicated(['posto','data']).any()
assert d.groupby('posto').data.diff().min().days>=7
tab=pd.read_csv('resultados.csv').set_index('teste')
if not tab.index.is_unique or set(tab.index)!={'principal','2000-09','2010-14','90pct'}:
 raise ValueError("Esperadas quatro linhas distintas dos recortes publicados")
if (not np.isfinite(tab.to_numpy(dtype=float)).all() or
    (tab['inf'] > tab['sup']).any() or (tab['ano_inf'] > tab['ano_sup']).any()):
 raise ValueError("Tabela não finita ou limites invertidos")
for test,t in tab.iterrows():
 b=d
 if test=='2000-09':b=d[d.data.dt.year<=2009]
 if test=='2010-14':b=d[d.data.dt.year>=2010]
 if test=='90pct':b=d[d.groupby('posto').y.transform('size')>=.9*(521+260)]
 assert b.posto.nunique()==t.postos and len(b)==t.semanas and b.y.sum()==t.eventos
 diferenca=(b.y-b['base'])**2-(b.y-b['novo'])**2
 if (diferenca.groupby(b.posto).sum()>0).sum()!=t['melhores']:
  raise ValueError(f"Contagem de postos com melhora inconsistente em {test}")
 ganho=t['base']-t['novo']
 if not (abs(ganho-t['ganho'])<1e-10 and abs(100*ganho/t['base']-t['percentual'])<1e-8):
  raise ValueError(f"Ganho inconsistente em {test}")
 for col in ['base','novo','estado','sazonal']:
  err=((b.y-b[col])**2).groupby(b.posto).mean().mean()
  assert abs(err-t['persistencia' if col=='estado' else col])<1e-10
if '--diario' not in sys.argv:
 print('Previsões e tabelas consistentes')
 sys.exit()
if not all(any(Path('.').glob(prefix+'*zip')) for prefix in ('03','05')):
 raise SystemExit("Conferência diária requer os arquivos externos 03 e 05")
def series(prefix,name):
 z=zipfile.ZipFile(next(Path('.').glob(prefix+'*zip')))
 df=pd.read_csv(z.open(next(k for k in z.namelist() if k.endswith('/'+name+'.csv'))))
 df.index=pd.to_datetime(df.iloc[:,:3])
 return df.iloc[:,3:].where(df.iloc[:,3:]>=0)
Q=series('03','streamflow_mmd');P=series('05','precipitation_AWAP').reindex(Q.index)
w=pd.read_csv('pesos.csv');n=0
for i,r in d.groupby('posto'):
 q=Q[i].to_numpy();p=P[i].to_numpy();lim=np.nanpercentile(Q[i].loc['1990':'1999'],5)
 for row in r.iloc[[0,len(r)//2,-1]].itertuples():
  j=Q.index.get_loc(row.data)
  assert Q.index[j]==P.index[j] and row.y==int(min(q[j+1:j+8])<lim)
  drops=[math.log(q[u-1]/q[u]) for u in range(j-364,j+1) if q[u-1]>q[u]>0 and all(v<1 for v in p[u-2:u+1])]
  assert len(drops)>=10
  k=statistics.median(drops);ang=2*math.pi*row.data.dayofyear/365.25
  x=[1,math.sin(ang),math.cos(ang),math.log1p(p[j]),math.log1p(sum(p[j-6:j+1])),math.log(q[j]+.001),math.log(sum(q[j-6:j+1])/7+.001),math.log((q[j]+.001)/(q[j-6]+.001)),math.log((q[j]+.001)/(lim+.001)),float(q[j]<lim),k,k*math.log(q[j]+.001)]
  for m in ['base','novo']:
   vals=w[w.modelo==m]
   z=sum((v-a.media)*a.peso/a.dp for v,a in zip(x,vals.itertuples()))
   assert abs(getattr(row,m)-1/(1+math.exp(-z)))<1e-9
  n+=1
print('Conferência diária direta:',n)
