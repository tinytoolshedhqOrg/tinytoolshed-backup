
import csv,collections,sys,json,urllib.request,time,datetime
sys.path.insert(0,'/workspace/marketing/monthly');from classify import classify
D='/workspace/marketing/monthly/data/'
cur=list(csv.DictReader(open(D+'2027-01/all_classified.csv')));prev=list(csv.DictReader(open(D+'2026-12/all_classified.csv')))
P=[r for r in cur if r['chart']=='paid'];PP=[r for r in prev if r['chart']=='paid']
for r in PP: r['need']=classify(r['name'],r['genre_id'])
a=collections.Counter(r['need'] for r in P if r['need']!='遊戲');b=collections.Counter(r['need'] for r in PP if r['need']!='遊戲')
for k in sorted(set(a)|set(b),key=lambda k:-a[k]): print('NEED',k,b[k],'->',a[k])
print('total nongame',sum(b.values()),'->',sum(a.values()))
for c in 'us gb jp de fr kr br mx tw hk'.split():
  print('G',c,sum(1 for r in PP if r['country']==c and r['need']=='遊戲'))
print('OTHER', [(r['country'],r['rank'],r['name'][:25]) for r in P if r['need'].startswith('其他')])
print('LastElevator genre', [(r['country'],r['category'],r['genre_id']) for r in P if 'Last Elevator' in r['name']][:2])
def pos(rows,p): return [(r['country'],r['rank'],r['price'],r['currency']) for r in rows if p.lower() in r['name'].lower()]
for p in ['Chromagraph','Streaks','Things 3','上次是什麼時候','IvyPod','Ripple Player','Deck-Man','Chord Lab','Sumline','FoldTick','mute','Sidefill','知識勇者','AutoSnore','DuoFridge','Duo Aquarium','Cat Calendar','DayPic','DayGrid','YoungPhoto','280blocker','短語鍵盤','Todo List','Cat Todo','The Last Elevator','Super 808','Tactly','紙鴿','AnkiMobile','DVSA','Hazard']:
  print('T',p,'NOW',pos(P,p),'PREV',pos(PP,p))
for p in ['been ages','好久沒了','decibel','分貝','kettle','壺鈴','急廁']:
  print('CHUN',p,[(r['country'],r['chart'],r['rank']) for r in cur if p in r['name'].lower()])
ids={'6760900452':'tw','6833069370':'tw','6783645792':'tw','6849541049':'tw','6762740657':'tw','6760577332':'tw','6753172187':'tw','892542000':'gb','6822074325':'gb','6843055847':'hk','6819721109':'hk','6850168516':'us','6838600152':'us','6846376203':'de','432791399':'us','963034692':'us','6804630574':'jp','6762279908':'hk','6778774809':'hk','6760786144':'br','6759580674':'gb','6852348881':'us','6801866888':'tw'}
out={};t0=datetime.datetime.now()
for i,c in ids.items():
  j=None
  for t in range(4):
    try: j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://itunes.apple.com/lookup?id={i}&country={c}',headers={'User-Agent':'Mozilla/5.0'}),timeout=20));break
    except Exception: time.sleep(3)
  time.sleep(1.2)
  if not j or not j['resultCount']: print('L',i,c,'none');continue
  x=j['results'][0];out[i]=x
  print('L',i,c,x['trackName'][:40],'|',x.get('formattedPrice'),'| rating',round(x.get('averageUserRating',0),2),x.get('userRatingCount'),'| rel',x.get('releaseDate','')[:10],'|',x.get('primaryGenreName'),'|',x['trackViewUrl'].split('?')[0],'| IAP' if x.get('features') else '', '|', x.get('description','')[:160].replace('\n',' '))
json.dump(out,open(D+'2027-01/lookup_benchmarks.json','w'),ensure_ascii=False)
print('lookup',t0,datetime.datetime.now())
