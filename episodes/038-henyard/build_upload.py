import json,os,glob
W='/home/claude/work/038'
M=json.load(open('meta.json'));T=json.load(open(W+'/timeline.json'))
def ts(s): s=int(s);return f"{s//60}:{s%60:02d}"
E=json.load(open('episode.json'));L=E['lines'] if isinstance(E,dict) else E
ch=[(0,"Cold open")]
for i,l in enumerate(L):
    if l.get('say','').startswith('Chapter '): ch.append((T['starts'][i],l['show']))
gov=[s for s in M['sources'] if not s[0].startswith('Footage')]
pool={}
for f in glob.glob('footage_pool_*.json'):
    for c in json.load(open(f)): pool[c['name']]=c
def used(blocks):
    out={}
    for b in blocks:
        p=b['spec'].get('_path')
        if p and b['spec'].get('type')=='clip':
            n=os.path.basename(p)[:-4]
            c=pool.get(n)
            if c: out.setdefault(c['src'],c)
    return out
seen=used(T['blocks'])
fl="\n".join(f"{c['outlet']} {c['date']} {s}" for s,c in seen.items())
d=M['summary']+"\n\nChapters:\n"+"\n".join(f"{ts(a)} {b}" for a,b in ch)
d+="\n\nSources (public records and reporting):\n"+"\n".join(f"- {t}: {u}" for t,u in gov)
d+="\n\nReal footage (outlet, date posted, youtu.be video ID):\n"+fl
d+="\n\nNo photograph of the defendants is used. Documents shown are U.S. government works (public domain); the DOJ release text is re-typeset."
d+="\n\nEvery quotation on screen is verbatim from the source shown with it. Allegations are labelled as such; an indictment is not evidence of guilt, and Tiffany Henyard and Kamal Woods are presumed innocent. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n"+M['hashtags']+"\n\n"+M['question']+"\n"
b=len(d.encode());print(b,len(seen))
if b>4900:
    keep=list(seen.items())
    while len(d.encode())>4900 and keep:
        keep.pop();fl="\n".join(f"{c['outlet']} {c['date']} {s}" for s,c in keep)
        d=d.split("Real footage")[0]+"Real footage (outlet, date posted, youtu.be video ID):\n"+fl+"\n\nNo photograph"+d.split("\n\nNo photograph",1)[1]
    print('trimmed',len(d.encode()))
base=dict(channel="sworn",categoryId="27")
os.makedirs('upload',exist_ok=True)
json.dump(dict(base,title=M['title'],description=d,tags=M['tags'],publishAt="2026-12-26T17:00:00Z",type="long",comment=M['question']),open('upload/long.json','w'),indent=1,ensure_ascii=False)
tags=M['tags'][:8]
sl=[("short1","2026-12-26T15:00:00Z"),("short2","2026-12-26T23:00:00Z"),("short3","2026-12-27T15:00:00Z"),("short4","2026-12-27T23:00:00Z")]
for n,(f,t) in enumerate(sl,1):
    s=json.load(open(f+'.json'))
    sd=dict(base,title=s['title'],description="On Dec. 15, 2026, federal prosecutors in Chicago unsealed an indictment against former Dolton, Illinois mayor Tiffany Henyard and Kamal Woods (U.S. v. Henyard, N.D. Ill.). Everything here is what the indictment alleges; an indictment is not evidence of guilt and both are presumed innocent. Sources: the indictment, U.S. Attorney's Office release and news reports; real news footage is credited in the full video. Narration uses a synthetic voice.\n\nFull case on the channel.\n\n#TiffanyHenyard #Dolton #courtcase #shorts",tags=tags,publishAt=t,type="short",long_run="sworn-038-long")
    json.dump(sd,open(f'upload/s{n}.json','w'),indent=1,ensure_ascii=False)
