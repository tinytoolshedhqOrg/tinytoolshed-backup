
import csv,sys,collections,json
sys.path.insert(0,'/workspace/marketing/monthly')
from classify import classify
D='/workspace/marketing/monthly/data/'
def load(m):
  return list(csv.DictReader(open(D+m+'/all.csv')))
cur=load('2026-12'); prev=load('2026-11')
for r in cur: r['need']=classify(r['name'],r['genre_id'])
w=csv.DictWriter(open(D+'2026-12/all_classified.csv','w'),fieldnames=cur[0].keys());w.writeheader();w.writerows(cur)
print('feed_updated', sorted(set(r['feed_updated'] for r in cur))[:1], sorted(set(r['feed_updated'] for r in cur))[-1:])
cnt=collections.Counter((r['country'],r['chart']) for r in cur); print('counts',dict(cnt))
pk=set((r['country'],r['chart'],r['id']) for r in prev)
P=[r for r in cur if r['chart']=='paid']
ng=[r for r in P if r['need']!='遊戲']
print('need totals', collections.Counter(r['need'] for r in ng).most_common(14))
prevng=[r for r in prev if r['chart']=='paid']
for r in prevng: r['need']=classify(r['name'],r['genre_id'])
print('prev need totals (reclassified)', collections.Counter(r['need'] for r in prevng if r['need']!='遊戲').most_common(14))
for c in 'us gb jp de fr kr br mx tw hk'.split():
  pc=[r for r in P if r['country']==c]; g=sum(r['need']=='遊戲' for r in pc); g25=sum(r['need']=='遊戲' for r in pc if int(r['rank'])<=25)
  top=collections.Counter(r['need'] for r in pc if r['need']!='遊戲').most_common(4)
  new=[r for r in pc if (c,'paid',r['id']) not in pk and r['need']!='遊戲']
  print(c,'n',len(pc),'games',g,'g25',g25,top,'| new nongame',len(new),'new games',sum(1 for r in pc if (c,'paid',r['id']) not in pk and r['need']=='遊戲'))
  for r in new[:30]: print('   NEW',r['rank'],r['name'][:40],r['price'],r['currency'],r['need'],r['id'])
ids=collections.Counter(r['id'] for r in ng); names={r['id']:r['name'] for r in ng}
print('multi-country nongame', [(names[i],n) for i,n in ids.most_common(15)])
G=[r for r in cur if r['chart']=='grossing']
for c in 'us gb jp de fr kr br mx tw hk'.split():
  gc=[r for r in G if r['country']==c]; print('gross',c,'games',sum(r['need']=='遊戲' for r in gc),'top3',[x['name'][:20] for x in gc[:3]],'new',sum(1 for r in gc if (c,'grossing',r['id']) not in pk))
