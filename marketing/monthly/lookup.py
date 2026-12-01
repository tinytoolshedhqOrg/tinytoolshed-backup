
import csv,json,urllib.request,datetime,collections
D='/workspace/marketing/monthly/data/'
cur=list(csv.DictReader(open(D+'2026-12/all_classified.csv')));prev=list(csv.DictReader(open(D+'2026-11/all.csv')))
def pos(rows,pat):
  return [(r['country'],r['chart'],r['rank'],r['price'],r['currency']) for r in rows if pat.lower() in r['name'].lower()]
import time
for p in [] and ['Chromagraph','上次是什麼時候','DayPic','DayGrid','Cat Calendar','計算機鍵盤','短語鍵盤','FlickMe','280blocker','Berryfilm','베리필름','2AM CAM','AirPong','Streaks','Wipr','YoungPhoto']:
  print(p,'NOW',pos(cur,p),'PREV',[x[:3] for x in pos(prev,p)])
ids={'6829525653':'kr','6827445474':'hk','6830004679':'tw','6749001071':'hk','6480501528':'hk','6831678517':'jp','6828383349':'tw','6746705608':'tw','6837332681':'tw','6819150080':'us','6822738484':'gb','6823045499':'us','6828347986':'gb','6817070335':'tw','6832087760':'tw','904237743':'us','963034692':'us','6791820112':'tw','6751397514':'hk','6447090616':'tw','6801866888':'tw'}
out={}
for i,c in ids.items():
  j=None
  for t in range(4):
    try:
      j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://itunes.apple.com/lookup?id={i}&country={c}',headers={'User-Agent':'Mozilla/5.0'}),timeout=20));break
    except Exception as e: time.sleep(3)
  time.sleep(1.5)
  if j is None: print(i,'fail');continue
  if j['resultCount']:
    a=j['results'][0];out[i]=a
    print(i,c,a['trackName'][:40],'|',a.get('formattedPrice'),'| rating',round(a.get('averageUserRating',0),2),a.get('userRatingCount'),'| released',a.get('releaseDate','')[:10],'|',a.get('primaryGenreName'),'|',a['trackViewUrl'].split('?')[0])
  else: print(i,c,'none')
json.dump(out,open(D+'2026-12/lookup_benchmarks.json','w'),ensure_ascii=False)
print(datetime.datetime.now())
