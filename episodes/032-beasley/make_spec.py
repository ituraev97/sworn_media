#!/usr/bin/env python3
"""Episode 032 — Malik Beasley: pleaded guilty Dec 9, 2026 (E.D.N.Y., 26-CR-190, wire fraud conspiracy).
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = json.load(open(os.path.join(HERE, "footage_pool.json")))
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
SI = "U.S. Attorney's Office, E.D.N.Y., release, Jun. 29, 2026"
SD = "U.S. Attorney's Office, E.D.N.Y., release, Dec. 9, 2026"
def doc(key, kicker, title, src, pan=None):
    img, a, b = HL[key]
    if pan is None:
        c = a + (b - a) / 2; pan = [max(0.0, round(c - 0.22, 3)), max(0.0, round(c - 0.16, 3))]
    return dict(type="doc", img=f"img/{img}.jpg", pan=pan, hl=[0.0, a, 1.0, round(b - a, 4)], kicker=kicker, title=title, src=src)
LABEL = {}; PLAN = {}; GROUP = {}
def fmt(d):
    dt = datetime.date.fromisoformat(d); return dt.strftime("%b ") + str(dt.day) + dt.strftime(", %Y")
_t = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
for c in POOLJ:
    LABEL[c["name"]] = f"Source: {c['outlet']} · video posted {fmt(c['date'])}"
    PLAN[c["name"]] = _t(c["end"]) - _t(c["start"])
    d = c["date"]
    GROUP[c["name"]] = c["grp"]
def clen(n):
    p = f"{W}/footage/{n}.mp4"
    if not os.path.exists(p): return float(PLAN[n])
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)
def has_video(n):
    p = f"{W}/footage/{n}.mp4"
    if not os.path.isdir(f"{W}/footage") or not os.listdir(f"{W}/footage"): return True
    if not os.path.exists(p): return False
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name", "-of", "csv=p=0", p], capture_output=True, text=True)
    return bool(r.stdout.strip())
CL = {}; ptr = {}
def take(n, d):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    a = ptr[n]
    if a + d > CL[n] - 0.2: a = max(0.0, CL[n] - 0.2 - d)
    ptr[n] = a + d + 0.5
    return round(a, 2)
def clipscene(n, d): return {"type": "clip", "file": f"footage/{n}.mp4", "from": take(n, d + 0.6), "label": LABEL[n]}
def ok(n): return n not in SKIP and has_video(n)
def mkpool(g):
    # interleave: first window of every video, then second windows ... (max variety)
    names = [c["name"] for c in POOLJ if GROUP[c["name"]] == g and ok(c["name"])]
    byw = {}
    for n in names: byw.setdefault(int(n.rsplit("_", 1)[1]), []).append(n)
    out = []
    for w in sorted(byw): out += byw[w]
    return out
POOLS = {k: mkpool(k) for k in ("PLEA", "IND", "PROBE", "CAREER")}; CUR = {k: 0 for k in POOLS}
def cap(n):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    return CL[n] - ptr[n] - 0.2
SRCUSE = {}
def nx(k, n):
    # least-used source first (max variety), preferring pool k; never wrap a clip to 0.0
    r = []
    for _ in range(n):
        best = None
        for pk in [k] + [x for x in ("IND", "PROBE", "PLEA", "CAREER") if x != k]:
            for nm in POOLS[pk]:
                if nm in r or cap(nm) < 5.0: continue
                u = SRCUSE.get(nm.rsplit("_", 1)[0], 0) + (0 if pk == k else 0.5)
                if best is None or u < best[0]: best = (u, nm)
        if best:
            r.append(best[1]); SRCUSE[best[1].rsplit("_", 1)[0]] = SRCUSE.get(best[1].rsplit("_", 1)[0], 0) + 1
    return r
def L(say, kind, payload, show=None, tone="normal", clips=None, at=0.5): return (say, kind, payload, show, tone, clips, at)
C = lambda say, pool, n=6, show=None, tone="normal": L(say, "C", (pool, n), show, tone)
G = lambda say, scene, show=None, tone="normal", clips=None, at=0.5: L(say, "G", scene, show, tone, clips, at)
CH = lambda n, t, pool="IND": L(t, "CH", dict(type="chapter", n=n, title=t), None, "normal", (pool,))

lines = [
 # ---- COLD OPEN
 C("Wednesday, December ninth, twenty twenty-six. A federal courthouse in Brooklyn. Malik Beasley, a nine-year veteran of the N-B-A, stands before a judge and pleads guilty.", "PLEA", 5, tone="hype"),
 C("He pleaded guilty to one count of wire fraud conspiracy. The Justice Department says he took bribes to fix his own performance in N-B-A games, so other people could bet on it.", "PLEA", 5),
 G("Here is how the Justice Department's release puts it. Quote, a scheme to accept bribes to fix his performance during multiple N-B-A games, which enabled his co-conspirators to place successful fraudulent wagers.", doc("plea_lead", "U.S. ATTORNEY · DEC 9, 2026", "“…a scheme to accept bribes to fix his performance during multiple NBA games…”", SD), clips=("PLEA", 1), at=0.55),
 C("Those bets totaled hundreds of thousands of dollars. And the bribes, the Justice Department says, typically came by having his gambling debts to Davis reduced or paid off.", "PLEA", 4, tone="hype"),
 G("How does a nine-year pro end up here? What exactly did he do in those games? And what does the government say he faces? This is the case, from the court record and the reporting.", dict(type="title", kicker="SWORN · CASE 032 · PLEADED GUILTY", title="The Gatekeeper", sub="Malik Beasley and the fixed NBA games"), clips=("PLEA", 1), at=0.4),
 # ---- I THE SHOOTER
 CH("I", "The Shooter", "CAREER"),
 C("Beasley was a first-round pick in twenty sixteen. ESPN reports he played nine seasons for six teams, and earned nearly sixty million dollars. The Justice Department lists him as thirty years old, from Atlanta, Georgia.", "CAREER", 4),
 C("By twenty twenty-four and twenty twenty-five he had emerged as a top three-point shooter with the Detroit Pistons, ESPN says. CBS reports he made three hundred nineteen threes that season, and averaged sixteen points.", "CAREER", 4),
 C("He has not played in the N-B-A since. CBS reported in June that he played briefly for a team in Puerto Rico earlier this year.", "CAREER", 3),
 C("Then, in June twenty twenty-five, news of a federal investigation broke. ESPN says it came while he was negotiating a three-year, forty-two million dollar deal with Detroit.", "IND", 5),
 # ---- II THE GATEKEEPER
 CH("II", "The Gatekeeper"),
 G("The Justice Department describes the arrangement like this. Beasley agreed with his former teammate Ed Davis, known to the other defendants as his gatekeeper, that he would underperform, and at times overperform, relative to his betting statistics.", doc("plea_scheme", "U.S. ATTORNEY · DEC 9, 2026", "“…known to the other co-defendants as Beasley’s ‘gatekeeper’…”", SD), clips=("IND", 1), at=0.6),
 C("These were not bets on who would win. They were wagers conditioned on one player's performance. Davis and the others, the release says, used that non-public information to place fraudulent wagers.", "IND", 4),
 C("In return, the Justice Department says, Beasley received bribes, typically by having his gambling debts to Davis reduced or paid off.", "PLEA", 4, tone="hype"),
C("ABC News reported that prosecutors said he defrauded betting platforms of more than two hundred thousand dollars. The Justice Department says the bets went through multiple betting operators.", "IND", 4),
 C("ESPN reports that in December twenty twenty-three, Davis texted Beasley, quote, Only way you can beat Vegas is sports betting.", "IND", 3),
 C("Davis, CBS reported, had been out of the league since twenty twenty-two, after a twelve-year career with eight franchises.", "IND", 3),
 # ---- III THREE GAMES
 CH("III", "Three Games"),
 G("January twenty-sixth, twenty twenty-four. Bucks against Cavaliers. Before the game, the release says, Beasley told Davis he intended to underperform on rebounding. Many of the fraudulent wagers were successful.", doc("plea_g1", "U.S. ATTORNEY · DEC 9, 2026", "JANUARY 26, 2024 · BUCKS vs. CAVALIERS", SD), clips=("IND", 1), at=0.65),
 G("February twenty-seventh. Bucks against Hornets. This time he intended to underperform on points, and overperform on rebounding. Again, the release says, many of the wagers were successful.", doc("plea_g2", "U.S. ATTORNEY · DEC 9, 2026", "FEBRUARY 27, 2024 · BUCKS vs. HORNETS", SD), clips=("IND", 1), at=0.65),
 G("March tenth. Bucks against Clippers. Beasley intended to overperform on rebounding. Once more, many of the wagers were successful.", doc("plea_g3", "U.S. ATTORNEY · DEC 9, 2026", "MARCH 10, 2024 · BUCKS vs. CLIPPERS", SD), clips=("IND", 1), at=0.65),
 C("Those are three examples of several influenced games, the Justice Department says. Added up, the fraudulent wagers on his fixed performance came to hundreds of thousands of dollars.", "IND", 4, tone="hype"),
 G("According to the plea agreement, the loss figure exceeds two hundred thousand dollars, L-A Magazine reported.", dict(type="stat", kicker="PLEA AGREEMENT · PER L.A. MAGAZINE", value="$200,000+", label="loss figure in the plea agreement", src="L.A. Magazine, Dec. 9, 2026"), clips=("PLEA", 1), at=0.5),
 # ---- IV THE INDICTMENT
 CH("IV", "The Indictment"),
 C("On Monday, June twenty-ninth, twenty twenty-six, an indictment was unsealed in Brooklyn. Six defendants. Beasley and Davis, plus William Brown, Robert Gorodetsky, Ernesto Plascencia, and a current N-B-A player agent, Paolo Zamorano.", "IND", 5),
 G("The charges. Wire fraud conspiracy. Bribery in sporting contests. Honest services wire fraud conspiracy. And money laundering conspiracy.", doc("ind_lead", "U.S. ATTORNEY · JUN 29, 2026", "Wire fraud conspiracy · bribery in sporting contests · honest services wire fraud conspiracy · money laundering conspiracy", SI), clips=("IND", 1), at=0.55),
C("F-B-I New York Assistant Director in Charge James Barnacle said, quote, As alleged, Malik Beasley allowed himself to be bought and altered his gametime performance to line pockets of Ed Davis and his other co-conspirators. Again, that was the government's allegation at the time.", "IND", 5),
 C("Several of the defendants were arrested that day at locations across the country, the release said, and the Justice Department thanked F-B-I field offices in Charlotte, Los Angeles, Omaha, Chicago and Las Vegas.", "IND", 4),
 C("U.S. Attorney Joseph Nocella said, quote, the defendants turned professional basketball into a criminal betting operation. That was an allegation. The release said all the defendants were presumed innocent unless and until proven guilty.", "IND", 5),
 C("If convicted, each defendant faced up to twenty years on the wire fraud conspiracy counts and the money laundering count, and five years on the bribery count.", "IND", 3),
 C("In July, Beasley pleaded not guilty and was released on a hundred thousand dollar bond, L-A Magazine reported.", "IND", 3),
C("In August, L-A Magazine reported, he added attorney Jeffrey Lichtman to his legal team. Then, by October, L-A Magazine reported, his attorneys were negotiating a plea deal.", "IND", 4),
 C("He was not the first. The wider gambling sweep was announced on October twenty-third, twenty twenty-five, by F-B-I Director Kash Patel and the U.S. Attorney's Office in Brooklyn. Terry Rozier was charged in a sports betting case. Chauncey Billups and Damon Jones were charged in a separate rigged poker case. Lawyers for Rozier and Billups disputed the charges, CBS reported.", "PROBE", 6),
 C("In April twenty twenty-six, former N-B-A player Damon Jones became the first to plead guilty in the sweep, CBS reported. And ESPN notes Beasley is the second N-B-A player in three years to admit manipulating his performance in a betting scheme, after Jontay Porter.", "PROBE", 5),
 # ---- V THE PLEA
 CH("V", "The Plea", "PLEA"),
 C("On December ninth, Beasley pleaded guilty. Before Magistrate Judge Taryn Merkl in Brooklyn, he admitted the scheme.", "PLEA", 5, tone="hype"),
 C("ESPN reports he told the court, quote, In those games, I changed the way I played. He said he did it to repay gambling debts.", "PLEA", 4),
 C("According to L-A Magazine, he also said, quote, I knew what I was doing and I am sorry to the game, my teammates and the Bucks.", "PLEA", 4),
 G("In the plea release, Nocella said, quote, When a professional athlete fixes his performance, cheaters win, and everyone else loses.", doc("plea_nocella", "U.S. ATTORNEY · DEC 9, 2026", "“When a professional athlete fixes his performance, cheaters win, and everyone else loses.”", SD), clips=("PLEA", 1), at=0.5),
 C("Some details of the hearing drew attention. L-A Magazine reported that when the judge asked about alcohol in the previous forty-eight hours, Beasley said he had champagne and orange juice at seven thirty that morning. The government and the judge agreed the hearing could go on.", "PLEA", 5),
C("L-A Magazine also reported a lunch. Assistant U.S. Attorney Kaitlin Farrell said Beasley paid her bill at a restaurant after they made eye contact. She had the waiter void the transaction. Haney called it a gesture of kindness with no intent to influence the case, and the magistrate judge accepted that.", "PLEA", 5),
 C("Front Office Sports reported he had been recording Cameo videos that afternoon, less than an hour before the hearing was set to begin. The last one was finished at one forty-four in the afternoon. The hearing was set for two thirty.", "PLEA", 4),
C("Personal Cameo videos from him mostly cost under thirty dollars, Front Office Sports reported, and he had eighty-three reviews. His lawyer called the day, quote, a day of atonement and acceptance of responsibility.", "PLEA", 4),
 C("The judge, ESPN reports, said gambling addiction can be very powerful, and hoped he would continue treatment. Beasley told the court he entered a gambling addiction program in twenty twenty-four.", "PLEA", 4),
C("The plea agreement runs eleven pages. L-A Magazine reported he also agreed to an obstruction-of-justice enhancement, and that the agreement shields him from additional charges in Brooklyn for certain obstruction conduct from December twenty twenty-three through June twenty twenty-six, if he complies.", "PLEA", 5),
 # ---- VI WHAT IS AHEAD
 CH("VI", "What Is Ahead", "PLEA"),
 C("Here are the terms. A maximum of twenty years. The government estimates twenty-four to thirty months in prison, L-A Magazine reported, if he gets full credit for accepting responsibility. A twenty-five thousand dollar forfeiture. And restitution, to be set at sentencing.", "PLEA", 5),
 G("The charge. One count of wire fraud conspiracy. Sentencing is set for October twenty-first, twenty twenty-seven, ESPN reports.", dict(type="verdict", kicker="UNITED STATES v. BEASLEY · 26-CR-190", stamp="PLEADED GUILTY", big="Wire fraud conspiracy", sub="Sentencing set for Oct. 21, 2027 (ESPN)", neutral=False), clips=("PLEA", 1), at=0.5),
 C("Under the plea agreement, L-A Magazine reported, the three remaining counts, bribery in sporting contests, honest services wire fraud conspiracy, and money laundering conspiracy, are to be dismissed at sentencing. He also agreed not to appeal a sentence of thirty-three months or less, L-A Magazine reported.", "PLEA", 5),
C("Let us put three numbers side by side. Twenty years is the legal maximum. Twenty-four to thirty months is the government estimate. And thirty-three months is the ceiling under which he gave up his right to appeal. But none of those is the sentence. That decision belongs to a judge, in October twenty twenty-seven.", "PLEA", 5, tone="hype"),
 C("The next day, December tenth, Ed Davis pleaded guilty too, to one count of wire fraud conspiracy. According to The Athletic, as reported by SportsBettingDime, he said, quote, I knew what I was doing was wrong and illegal.", "PLEA", 5),
 C("ESPN reports N-B-A spokesperson Mike Bass said, quote, Protecting the integrity of NBA competition remains our highest priority. Beasley's lawyer, Steve Haney, said, quote, This is not the end of the Malik Beasley story.", "PLEA", 5),
C("The case is being handled by the Business and Securities Fraud Section of the U.S. Attorney's Office in Brooklyn. Nocella said, quote, Our Office will not let anyone turn fair competition and America's pastimes into a rigged bet.", "PLEA", 4),
 C("So here are the numbers. Nine seasons. Nearly sixty million dollars earned. Hundreds of thousands of dollars in fraudulent wagers. And a government estimate of twenty-four to thirty months.", "PLEA", 5, tone="hype"),
 G("Sentencing is set for October twenty twenty-seven. A pro athlete who admitted fixing his own performance, and a government estimate of about two years. Is that enough? Tell us in the comments.", dict(type="end")),
]
def _fx(t):
    for a, b in [("N-B-A", "NBA"), ("F-B-I", "FBI"), ("L-A Magazine", "L.A. Magazine"), ("twenty twenty-three", "2023"), ("twenty twenty-four", "2024"), ("twenty twenty-five", "2025"), ("twenty twenty-six", "2026"), ("twenty twenty-seven", "2027"), ("twenty sixteen", "2016"), ("nearly sixty million dollars", "nearly $60 million"), ("forty-two million dollar", "$42 million"), ("three hundred nineteen", "319"), ("sixteen points", "16 points"), ("sixteen points", "16 points"), ("a hundred thousand dollar", "a $100,000"), ("two hundred thousand dollars", "$200,000"), ("twenty-five thousand dollar", "$25,000"), ("twenty-four to thirty months", "24 to 30 months"), ("thirty-three months", "33 months"), ("twenty years", "20 years"), ("five years", "5 years"), ("one forty-four", "1:44"), ("seven thirty", "7:30"), ("two thirty", "2:30"), ("forty-eight hours", "48 hours"), ("eighty-three", "83"), ("thirty dollars", "$30"), ("eleven pages", "11 pages")]:
        t = t.replace(a, b)
    return t
lines = [tuple([l[0], l[1], l[2], (l[3] if l[3] else _fx(l[0])), l[4], l[5], l[6]]) for l in lines]
out = []
for say, kind, payload, show, tone, clips, at in lines:
    item = {"say": say, "tone": tone, "pause": 0.5}
    if show and show != say: item["show"] = show
    d = len(say.split()) / 2.55
    if kind == "CH":   # chapter line = footage (variety), the chapter title sits in the label of a footage shot; card first
        item = {"say": "Chapter " + {"I":"one","II":"two","III":"three","IV":"four","V":"five","VI":"six"}[payload["n"]] + ". " + say + ".", "tone": "normal", "pause": 0.5, "show": f"Chapter {payload['n']}. {say}"}
        nm = nx(clips[0], 1)
        item["scene"] = clipscene(nm[0], 3.0)
        item["scene"]["label"] = f"CHAPTER {payload['n']} · {say.upper()} · " + LABEL[nm[0]].replace("Source: ", "")
    elif kind == "G":
        item["scene"] = payload
        if clips:
            pl, k = clips; cl = nx(pl, k); seg = max(2.5, d * (1 - at) / len(cl))
            item["cuts"] = [{"at": round(at + (1 - at) * q / len(cl), 3), "scene": clipscene(cl[q], seg)} for q in range(len(cl))]
    else:
        pl, nmax = payload
        n = max(1, min(nmax, -(-int(d * 10) // 55))); names = nx(pl, n); seg = d / n
        item["scene"] = clipscene(names[0], seg)
        if n > 1: item["cuts"] = [{"at": round(q / n, 3), "scene": clipscene(names[q], seg)} for q in range(1, n)]
    out.append(item)
json.dump({"label": "SWORN 032 · MALIK BEASLEY, THE GATEKEEPER", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
