import datetime as dt,json,urllib.request as web,time,os,re,math
from zoneinfo import ZoneInfo
from pathlib import Path
now=dt.datetime.now(ZoneInfo('America/New_York'))
today=now.date().isoformat()
def get(url,ext):
 if os.getenv('KAG_CACHE'):return json.loads(Path('/tmp/'+t+'.'+ext).read_text())
 time.sleep(.5)
 req=web.Request(url,headers={'User-Agent':'KAG Stock Intelligence choaalpha-lang@users.noreply.github.com'})
 return json.load(web.urlopen(req,timeout=35))
def day(s):return dt.date.fromisoformat(s)
out=[]
for t,cik in zip('MSFT GOOGL META AMZN AAPL'.split(),[789019,1652044,1326801,1018724,320193]):
 try:
  g=get(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010}.json','sec')['facts']['us-gaap']
  tags=['Revenues' if t=='GOOGL' else 'RevenueFromContractWithCustomerExcludingAssessedTax','NetIncomeLoss','NetCashProvidedByUsedInOperatingActivities','PaymentsToAcquireProductiveAssets' if t=='AMZN' else 'PaymentsToAcquirePropertyPlantAndEquipment']
  sets=[[x for x in g[k]['units']['USD'] if x['form'] in ['10-K','10-Q'] and x['filed']<=today and 'start' in x] for k in tags]
  last=max(sets[0],key=lambda x:(x['end'],x['filed']))
  end=last['end']
  refs={}
  def record(x):
   acc=x['accn']
   assert re.fullmatch(r'\d{10}-\d{2}-\d{6}',acc)
   refs[acc]=[x['form'],x['filed'],f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-','')}/{acc}-index.html"]
   return x['val']
  record(last)
  def quarter(xs,e):
   candidates=[x for x in xs if x['end']==e and x['filed']<=last['filed']]
   item=min(candidates[::-1],key=lambda x:(day(e)-day(x['start'])).days)
   n=(day(e)-day(item['start'])).days
   assert n>=80
   val=record(item)
   if n>100:
    prev=next(x for x in reversed(xs) if x['start']==item['start'] and 80<=(day(e)-day(x['end'])).days<=100 and x['filed']<=last['filed'])
    val-=record(prev)
   return val/1e9
  prior=max(x['end'] for x in sets[0] if 355<=(day(end)-day(x['end'])).days<=375)
  rows=[[e]+[quarter(xs,e) for xs in sets] for e in [prior,end]]
  annual=lambda xs:{x['end']:x for x in xs if x['form']=='10-K' and 350<(day(x['end'])-day(x['start'])).days<380}
  sales=annual(sets[0]+[x for key in ('Revenues','RevenueFromContractWithCustomerExcludingAssessedTax') if key!=tags[0] for x in g.get(key,{}).get('units',{}).get('USD',[]) if x.get('start') and x['filed']<=last['filed']])
  years=sorted(sales)[-5:]
  assert len(years)==5 and all(350<(day(y)-day(x)).days<380 for x,y in zip(years,years[1:]))
  flows=[(record(annual(sets[2])[y])-record(annual(sets[3])[y]))/1e9 for y in years]
  ends=sorted({x['end'] for x in sets[2] if 0<=(day(end)-day(x['end'])).days<350})
  assert len(ends)==4
  totals=[sum(quarter(xs,e) for e in ends) for xs in sets[1:3]]
  eps={x['end']:x for x in g['EarningsPerShareDiluted']['units']['USD/shares'] if x['form'] in ['10-Q','10-K'] and x.get('start') and 80<=(day(x['end'])-day(x['start'])).days<=100}
  fin=[years,flows,totals,[record(sales[y])/1e9 for y in (years[-4],years[-1])],[record(eps[e]) if e in eps else None for e in (prior,end)]]
 except (OSError,AssertionError,KeyError,ValueError,StopIteration):
  print('::warning::SEC unavailable for '+t+'; preserving prior filing')
  cached=next(x for x in json.loads(Path('market.js').read_text().split('=',1)[1]) if x[0]==t)
  last={'filed':cached[1]}
  rows=cached[3]
  fin=cached[6] if len(cached)>6 else None
  refs=dict(enumerate(cached[5]))
 prices=get(f'https://api.stockanalysis.com/api/symbol/s/{t}/history?range=1Y','price')['data']
 p=sorted([(day(x['t']).isoformat(),float(x['c'])) for x in prices if x['t']<today or (x['t']==today and now.hour>=18)],reverse=True)
 assert len(p)>=50 and len(set(d for d,c in p))==len(p) and all(math.isfinite(v) and v>0 for d,v in p)
 quote=[p[0][0],p[0][1],p[1][1],round(sum(v for d,v in p[:50])/50,4)]
 assert len(p)>=220
 def ma(n,skip=0):return sum(v for d,v in p[skip:skip+n])/n
 weeks={}
 for d,v in p:
  if day(d).isocalendar()[:2]<now.date().isocalendar()[:2] or day(d).weekday()==4:
   weeks.setdefault(day(d).isocalendar()[:2],(d,v))
 w=list(weeks.values())
 assert len(w)>=34
 def weekly(k):return sum(v for d,v in w[k:k+30])/30
 rs=None
 try:
  csv=Path('/tmp/sp.csv').read_text() if os.getenv('KAG_CACHE') else web.urlopen('https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500',timeout=10).read().decode()
  sp={d:float(v) for d,v in (l.split(',') for l in csv.splitlines()[1:] if ',' in l) if v and v!='.'}
  d0,c0=next((d,v) for d,v in p if (day(p[0][0])-day(d)).days>=182)
  rs=[d0,c0,sp[d0],sp[p[0][0]]]
 except (KeyError,OSError,ValueError):pass
 extra=[ma(150),ma(200),ma(200,20),w[0][0],w[0][1],weekly(0),weekly(4),rs]
 print(t,fin,extra)
 out.append([t,last['filed'],next(iter(refs.values()))[2],rows,quote,list(refs.values()),fin,extra])
path=Path('market.js')
if path.exists():
 old=json.loads(path.read_text().split('=',1)[1])
 assert all(x[4][0]>=y[4][0] and x[3][1][0]>=y[3][1][0] for x,y in zip(out,old))
path.write_text('const data='+json.dumps(out,allow_nan=False)+'\n')
