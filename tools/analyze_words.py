import json,re,collections as C,statistics as st,sys
d=json.load(open(sys.argv[1]))
def txt(x): return ' '.join((s.get('plaintext') or '') for s in (x['subtitles'] or [])[:1]).replace('\n',' ').replace('[music]','').replace('  ',' ').strip()
V=[x for x in d if len(txt(x).split())>100]
T=' '.join(txt(x) for x in V); low=T.lower()
S=[s for x in V for s in re.split(r'(?<=[.?!])\s+',txt(x)) if s]
L=[len(s.split()) for s in S]
print('sentences',len(S),'words',len(T.split()))
b=C.Counter('1-4' if n<=4 else '5-9' if n<=9 else '10-14' if n<=14 else '15-19' if n<=19 else '20-29' if n<=29 else '30+' for n in L)
for k in ['1-4','5-9','10-14','15-19','20-29','30+']: print(f"len {k:6s} {b[k]:3d} {100*b[k]/len(S):4.0f}%")
print('stdev of sentence length',round(st.pstdev(L),1))
# rhythm: short after long
sl=sum(1 for a,c in zip(L,L[1:]) if a>=15 and c<=6); print('long->short punch pairs',sl, 'of', len(L)-1)
print('SHORT SENTENCES (<=5 words):'); print(' | '.join(s for s in S if len(s.split())<=5))
print('QUESTIONS:'); print(' | '.join(s for s in S if s.endswith('?')))
w=re.findall(r"[a-z']+",low); n=len(w)
print('avg word len',round(sum(map(len,w))/n,2),'words<=6 letters %',round(100*sum(len(x)<=6 for x in w)/n))
syl=lambda x:max(1,len(re.findall(r'[aeiouy]+',x.rstrip('e'))))
print('1-syllable %',round(100*sum(syl(x)==1 for x in w)/n),'3+ syll %',round(100*sum(syl(x)>=3 for x in w)/n))
print('contractions',sum("'" in x and not x.endswith("'s") for x in w), "'s",sum(x.endswith("'s") for x in w))
stop=set("the a an and to of in it is he his you that on for with but so at was they be as this all just her him she by from your are one up out i we or has have had into their them its then if not like when there what now who would can it's he's that's every down off back over".split())
cw=C.Counter(x for x in w if x not in stop and len(x)>2)
print('TOP CONTENT WORDS',cw.most_common(70))
groups={
'intensifiers':r"\b(way|so|just|even|right|straight|exactly|completely|totally|really|actually|literally|perfectly|still|single|whole|entire|biggest|tiny|little|giant|huge)\b",
'casual':r"\b(guy|buddy|pal|bucks|gonna|okay|well|man|kid|sure enough|of course|pretty sure|fancy word|any sane person|like a normal person|story of my life)\b",
'speech tags':r"\b(goes|says|said|asks|yells|screams|swears|swore|nods|shrugs|laughs)\b",
'action verbs':r"\b(slams?|slammed|smash\w*|grabs?|drops?|dropped|snaps?|crash\w*|bursts?|rips?|kicks?|yank\w*|drags?|slides?|bangs?|chops?|plows?|tosses|bolts?|blast\w*|swirls|punch\w*|shoveled|cranks|beats|clangs|curls|spat|tore|fired|poured|sawed|drilled|buried|painted|bent|loaded|scanned|snuck|stole)\b",
'emotion words':r"\b(scared|terrified|frightened|furious|thrilled|laughing|laughs?|suspicious|insane|happier|miserable|bad|weird|strange|terrifying|worst|love|losing his mind|feels bad|smiling|smiles)\b",
'time/sequence':r"\b(then|next morning|that night|one night|eventually|until|by the end|the second|within a year|weeks later|later|at first|finally|meanwhile|by the time)\b",
'contrast':r"\b(but|yet|instead|except|until|still|even when|no matter)\b",
'reveal markers':r"\b(you see|that's because|it's called|called|turns out|in real life|technically|apparently|which means|which is)\b",
'self Q&A':r"\b(wait|not really|how is that possible|but how|so how|so what does he do|wait, what)\b",
}
for k,p in groups.items():
  c=C.Counter(m.group(0) for m in re.finditer(p,low)); print(f"{k.upper()} ({sum(c.values())}):",c.most_common(30))
print('SIMILES:',' | '.join(m.group(0) for m in re.finditer(r"\blike (a|an|it's|he's|the|always)? ?[a-z' ]{3,30}",low)))
print('CTA words:',{k:low.count(k) for k in ['subscribe','follow','comment','like this','part 2','link','share','would you','be honest']})
titles=[x['title'] for x in V]; tw=C.Counter(re.findall(r"[A-Za-z']+",' '.join(titles)))
print('TITLE words',tw.most_common(30)); print('title lens',sorted(len(t.split()) for t in titles))
