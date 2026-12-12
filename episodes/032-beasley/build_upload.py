import json,datetime
W='/home/claude/work/032'
M=json.load(open('meta.json'));T=json.load(open(W+'/timeline.json'))
def ts(s): s=int(s);return f"{s//60}:{s%60:02d}"
E=json.load(open('episode.json'));ch=[(0,"Cold open")]
for i,l in enumerate(E['lines']):
    if l['say'].startswith('Chapter '): ch.append((T['starts'][i],l['show']))
gov=[s for s in M['sources'] if not s[0].startswith('Footage')]
foot=[s for s in M['sources'] if s[0].startswith('Footage')]
import re
P=json.load(open('footage_pool.json'));skip=set(json.load(open('skip.json')))
seen={};
for c in P:
    if c['name'] in skip: continue
    seen.setdefault(c['src'],c)
fl="\n".join(f"{c['outlet']} {c['date']} {s}" for s,c in seen.items())
d=M['summary']+"\n\nChapters:\n"+"\n".join(f"{ts(a)} {b if b.startswith('Chapter') else b}" for a,b in ch)
d+="\n\nSources (public records and reporting):\n"+"\n".join(f"- {t}: {u}" for t,u in gov)
d+="\n\nReal footage (outlet, date posted, youtu.be video ID):\n"+fl
d+="\n\nPhoto credit: "+M['photo_credit']+". Thumbnail portrait background is an AI illustration based on that photo."
d+="\n\nEvery quotation on screen is verbatim from the source shown with it. Documents shown are U.S. government works (public domain); DOJ release text is re-typeset. Allegations are labelled as such. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n"+M['hashtags']+"\n\n"+M['question']+"\n"
print(len(d.encode()))
base=dict(channel="sworn",categoryId="27")
long=dict(base,title=M['title'],description=d,tags=M['tags'],publishAt="2026-12-13T17:00:00Z",type="long",comment=M['question'])
json.dump(long,open('upload/long.json','w'),indent=1,ensure_ascii=False)
st=json.load(open('make_shorts.py')) if False else None
import glob
sl=[("short1","2026-12-13T15:00:00Z"),("short2","2026-12-14T15:00:00Z"),("short3","2026-12-14T23:00:00Z"),("short4","2026-12-13T23:00:00Z")]
for n,(f,t) in enumerate(sl,1):
    s=json.load(open(f+'.json'))
    sd=dict(base,title=s['title'],description="Malik Beasley, a former NBA player, pleaded guilty on Dec 9, 2026 in federal court in Brooklyn (U.S. v. Beasley et al., E.D.N.Y., 26-CR-190) to one count of wire fraud conspiracy. Sources: U.S. Attorney's Office E.D.N.Y. press releases (Dec. 9 and Jun. 29, 2026); ESPN; real news footage credited in the full video. Narration uses a synthetic voice.\n\nFull case on the channel.\n\n#MalikBeasley #shorts #courtcase",tags=M['tags'][:8],publishAt=t,type="short",long_run="sworn-032-long")
    json.dump(sd,open(f'upload/s{n}.json','w'),indent=1,ensure_ascii=False)
