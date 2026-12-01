
import csv,collections,sys
sys.path.insert(0,'/workspace/marketing/monthly');from classify import classify
D='/workspace/marketing/monthly/data/'
cur=[r for r in csv.DictReader(open(D+'2026-12/all_classified.csv')) if r['chart']=='paid']
prev=[r for r in csv.DictReader(open(D+'2026-11/all.csv')) if r['chart']=='paid']
for r in prev: r['need']=classify(r['name'],r['genre_id'])
a=collections.Counter(r['need'] for r in cur if r['need']!='遊戲');b=collections.Counter(r['need'] for r in prev if r['need']!='遊戲')
for k in sorted(set(a)|set(b),key=lambda k:-a[k]): print(k,b[k],'->',a[k])
for p in ['been ages','好久沒了','decibel','分貝','kettle','壺鈴','急廁']:
  print(p,[(r['country'],r['rank']) for r in cur if p in r['name'].lower()])
for c in 'us gb jp de fr kr br mx tw hk'.split():
  print(c,'nongame',sum(1 for r in cur if r['country']==c and r['need']!='遊戲'))
