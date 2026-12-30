import zipfile,hashlib
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit
for f,h in [('protocolo.md','c799d13279aa2e10dd326470b95dd96ba265202aee79d0870f556f3acefcb2e0'),('pesos.csv','3df1753d9697dc193ee0f15b209e9559f560a0dcc9ba6165b4b905111219c1ea')]:
 assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
w=pd.read_csv('pesos.csv')
def read(p,name):
 with zipfile.ZipFile(next(Path('.').glob(p+'*zip'))) as z:
  return pd.read_csv(z.open(next(k for k in z.namelist() if k.endswith('/'+name+'.csv'))),encoding='latin1')
def series(p,name):
 d=read(p,name);d=d.set_index(pd.to_datetime(d.iloc[:,:3])).iloc[:,3:].loc['1990':'2014']
 assert d.index.equals(pd.date_range('1990-01-01','2014-12-31'))
 return d.where(d>=0)
a=read('02','location_boundary_area').set_index('station_id')
q=series('03','streamflow_mmd');p=series('05','precipitation_AWAP')
assert set(a.index)==set(q)==set(p)
a['cobertura']=q.loc[:'1999'].notna().mean()
a['limiar']=q.loc[:'1999'].quantile(.05)
ok=a.nested_status.eq('Not nested')
counts=[len(a),sum(ok)]
for mask in [a.daystart_P.eq(a.daystart_Q),a.catchment_area.between(100,20000),a.cobertura.ge(.85),a.limiar.gt(0)]:
 ok &=mask;counts.append(sum(ok))
a['elegivel']=ok
print('fluxo',counts)
def orig(start,end):return pd.date_range(f'{start}-01-01',pd.Timestamp(f'{end}-12-31')-pd.Timedelta(days=7),freq='7D')
ref=orig(1990,1999);idx=orig(2000,2009).append(orig(2010,2014))
def predict(x,m):
 v=w[w.modelo==m].set_index('termo')
 z=x.loc[:,v.index].sub(v.media).div(v.dp)
 return expit(z.to_numpy()@v.peso.to_numpy())
allrows=[]
for i in a.index[ok]:
 Q=q[i];P=p[i];L=a.at[i,'limiar'];angle=Q.index.dayofyear*2*np.pi/365.25
 fall=-np.log(Q.where(Q>0)).diff()
 k=fall.where((P.rolling(3).max()<1)&(fall>0)).rolling(365,min_periods=10).median()
 logQ=np.log(Q+.001)
 x=pd.DataFrame(dict(const=1,sin=np.sin(angle),cos=np.cos(angle),P=np.log1p(P),P7=np.log1p(P.rolling(7).sum()),
  Q=logQ,Q7=np.log(Q.rolling(7).mean()+.001),trend=np.log((Q+.001)/(Q.shift(6)+.001)),
  dist=np.log((Q+.001)/(L+.001)),estado=(Q<L).astype(int),extra=k,interacao=k*logQ))
 target=Q.rolling(7).min().shift(-7)
 y=(target<L).astype(float).where(target.notna())
 freq=y.loc[ref].groupby(ref.month).mean()
 b=x.loc[idx].assign(y=y.loc[idx],sazonal=idx.month.map(freq)).dropna()
 b['base']=predict(b,'base');b['novo']=predict(b,'novo')
 b['posto']=i
 allrows.append(b[['posto','y','estado','sazonal','base','novo']])
d=pd.concat(allrows).rename_axis('data')
a['semanas']=d.groupby('posto').size().reindex(a.index,fill_value=0)
a.to_csv('selecao.csv',float_format='%.10g')
d.to_csv('previsoes.csv.gz',compression={'method':'gzip','mtime':0},float_format='%.12g')
for c in ['estado','sazonal','base','novo']:d[c]=(d[c]-d.y)**2
records=[];groups=[]
for name,years,minimum in [('principal',idx,100),('2000-09',orig(2000,2009),100),('2010-14',orig(2010,2014),100),('90pct',idx,len(idx)*.9)]:
 r=d[d.index.isin(years)]
 r=r[r.groupby('posto').y.transform('size')>=minimum].copy()
 g=r.groupby('posto')
 b=g[['estado','sazonal','base','novo']].mean().assign(n=g.size(),eventos=g.y.sum())
 b['ganho']=b.base-b.novo;b['teste']=name;groups.append(b)
 diff=b.ganho.values
 ci=np.quantile(np.random.default_rng(26).choice(diff,(4000,len(b))).mean(1),[.025,.975])
 r['ano']=r.index.year;r['delta']=r.base-r.novo
 sums=r.groupby(['posto','ano']).delta.sum().unstack(fill_value=0).values
 cnt=r.groupby(['posto','ano']).size().unstack(fill_value=0).values
 wts=np.random.default_rng(26).multinomial(cnt.shape[1],np.ones(cnt.shape[1])/cnt.shape[1],4000)
 cya=np.quantile(np.nanmean(np.divide(wts@sums.T,wts@cnt.T,out=np.full((4000,len(cnt)),np.nan),where=wts@cnt.T>0),axis=1),[.025,.975])
 records.append([name,len(b),len(r),r.y.sum(),b.estado.mean(),b.sazonal.mean(),b.base.mean(),b.novo.mean(),diff.mean(),100*diff.mean()/b.base.mean(),*ci,*cya,sum(diff>0)])
out=pd.DataFrame(records,columns='teste postos semanas eventos persistencia sazonal base novo ganho percentual inf sup ano_inf ano_sup melhores'.split())
pd.concat(groups).to_csv('postos.csv',float_format='%.12g')
out.to_csv('resultados.csv',index=False,float_format='%.12g');print(out.to_string(index=False))
r=out.iloc[0]
print('CONFIRMA' if r.postos>=30 and r.eventos>=100 and r.percentual>=1 and r.inf>0 and min(out.ganho[1:3])>0 else 'NAO CONFIRMA')
