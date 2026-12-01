import json,re,collections,statistics as st
d=json.load(open(__import__('sys').argv[1]))
def txt(x): return ' '.join((s.get('plaintext') or '') for s in (x['subtitles'] or [])[:1]).replace('\n',' ').replace('[music]','').replace('  ',' ').strip()
def sec(x): h,m,s=map(int,x['duration'].split(':')); return h*3600+m*60+s
V=[x for x in d if sec(x)>=30]; V.sort(key=lambda x:-x['viewCount'])
rows=[]; allw=collections.Counter(); first=collections.Counter(); trans=collections.Counter()
for x in V:
  t=txt(x); w=t.split(); n=len(w); S=[s for s in re.split(r'(?<=[.?!])\s+',t) if s]
  sl=[len(s.split()) for s in S]
  low=t.lower()
  def pos(p):
    i=low.find(p); return None if i<0 else round(100*len(low[:i].split())/n)
  ys=[round(100*len(low[:m.start()].split())/n) for m in re.finditer(r'\byou see\b',low)]
  dlg=len(re.findall(r'"[^"]+"',t))
  nums=len(re.findall(r'\b\d[\d,\.]*\b|\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million)\b',low))
  you=len(re.findall(r'\byou\b|\byour\b',low))
  pres=len(re.findall(r"\b(is|are|goes|says|sees|walks|grabs|starts|has|gets|does|looks|turns|runs|pulls|puts|takes|comes|comes)\b",low))
  past=len(re.findall(r"\b(was|were|went|said|saw|walked|grabbed|started|had|got|did|looked|turned|ran|pulled|put|took|came)\b",low))
  end=S[-1]; cut=not re.search(r'[.?!]$',t.strip())
  rows.append(dict(title=x['title'],views=round(x['viewCount']/1e6,1),sec=sec(x),words=n,wps=round(n/sec(x),2),sents=len(S),avg_sent=round(st.mean(sl),1),max_sent=max(sl),
    hook=S[0],hook_words=len(S[0].split()),yousee=ys,dialog=dlg,nums=nums,you=you,pres=pres,past=past,cut_end=cut,end=end,
    then=low.count(' then'),but=len(re.findall(r'\bbut\b',low)),so=len(re.findall(r'\bso\b',low)),meanwhile='meanwhile' in low,
    laugh=bool(re.search(r'laugh',low)),first_word=w[0]))
  for s in S: first[s.split()[0].strip(',').lower()]+=1
json.dump(rows,open(__import__('sys').argv[2],'w'),indent=1)
print('n=',len(rows))
for k in ['sec','words','wps','sents','avg_sent','max_sent','hook_words','dialog','nums','you']:
  v=[r[k] for r in rows]; print(f"{k:10s} min={min(v)} med={st.median(v)} max={max(v)}")
print('yousee present in', sum(1 for r in rows if r['yousee']),'first-pos', sorted(r['yousee'][0] for r in rows if r['yousee']))
print('yousee count per script', [len(r['yousee']) for r in rows])
print('cut ending', sum(r['cut_end'] for r in rows), [r['title'] for r in rows if r['cut_end']])
print('laugh', sum(r['laugh'] for r in rows), 'meanwhile', sum(r['meanwhile'] for r in rows))
print('present vs past (sum)', sum(r['pres'] for r in rows), sum(r['past'] for r in rows))
print('sentence starters', first.most_common(25))
print('first words of script', collections.Counter(r['first_word'] for r in rows).most_common())
print('but/so/then per script med', st.median(r['but'] for r in rows), st.median(r['so'] for r in rows), st.median(r['then'] for r in rows))
for r in rows: print(f"{r['views']:5}M {r['sec']}s {r['words']}w {r['wps']}wps dlg={r['dialog']} you={r['you']} yousee={r['yousee']} | {r['hook'][:110]}")
