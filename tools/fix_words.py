"""Make words_fixed.json: script spelling + Whisper timing. Prints every place where the voice and script differ.
usage: fix_words.py <script_marked.txt> <words.json> <words_fixed.json>
Equal blocks keep Whisper times. Replaced blocks spread the Whisper time span over the script tokens by letter count.
Script words the voice skipped get a 0-length slot (printed as SKIP) so a human can check them."""
import json, re, sys, difflib
scr, wj, out = sys.argv[1:4]
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
toks = [t for t in open(scr).read().split() if not re.fullmatch(r'\[\w+\]', t)]
W = json.load(open(wj)); W = [(x['w'].strip(), x['s'], x['e']) for x in W if x['w'].strip()]
a, b = [norm(t) for t in toks], [norm(w[0]) for w in W]
sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False); R = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        R += [[toks[i1 + k], W[j1 + k][1], W[j1 + k][2]] for k in range(i2 - i1)]; continue
    sa, sb = toks[i1:i2], W[j1:j2]
    print(f'{op.upper():8} script: {" ".join(sa)!r:45} voice: {" ".join(w[0] for w in sb)!r}')
    if not sa: continue
    if sb: s0, e0 = sb[0][1], sb[-1][2]
    else:
        s0 = R[-1][2] if R else 0.0; e0 = s0
    L = [max(1, len(norm(t))) for t in sa]; tot = sum(L); c = s0
    for t, l in zip(sa, L):
        d = (e0 - s0) * l / tot; R.append([t, round(c, 3), round(c + d, 3)]); c += d
json.dump([{'w': w, 's': s, 'e': e} for w, s, e in R], open(out, 'w'), indent=0)
print(len(R), 'words written')
