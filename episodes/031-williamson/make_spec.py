#!/usr/bin/env python3
"""Episode 031 — Dana Williamson: sentenced Dec 10, 2026 (E.D. Cal., 2:25-cr-00258-TLN, Chief Judge Nunley), 24 months.
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = json.load(open(os.path.join(HERE, "footage_pool.json")))
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
SI = "Indictment, U.S. v. Williamson, No. 2:25-cr-00258-TLN (E.D. Cal.), Dkt. 1, filed Nov. 7, 2025"
SD = "U.S. Attorney's Office, E.D. Cal., release, Dec. 10, 2026 (re-typeset)"
SD1 = "U.S. Attorney's Office, E.D. Cal., release, Nov. 12, 2025 (re-typeset)"
SD2 = "U.S. Attorney's Office, E.D. Cal., release, May 14, 2026 (re-typeset)"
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
    g = "SENT" if d >= "2026-12-10" else "PLEA" if d >= "2026-04-01" else "COD" if d.startswith("2025-12") else "IND"
    GROUP[c["name"]] = g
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
    if a + d > CL[n] - 0.2: a = 0.0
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
POOLS = {k: mkpool(k) for k in ("SENT", "IND", "COD", "PLEA")}; CUR = {k: 0 for k in POOLS}
def nx(k, n):
    p = POOLS[k] or POOLS["IND"] or POOLS["SENT"]; r = []
    for _ in range(n): r.append(p[CUR[k] % len(p)]); CUR[k] += 1
    return r
def L(say, kind, payload, show=None, tone="normal", clips=None, at=0.5): return (say, kind, payload, show, tone, clips, at)
C = lambda say, pool, n=6, show=None, tone="normal": L(say, "C", (pool, n), show, tone)
G = lambda say, scene, show=None, tone="normal", clips=None, at=0.5: L(say, "G", scene, show, tone, clips, at)
CH = lambda n, t, pool="IND": L(t, "CH", dict(type="chapter", n=n, title=t), None, "normal", (pool,))
lines = [
 # ---- COLD OPEN
 C("Thursday, December tenth, twenty twenty-six. A federal courtroom in Sacramento. Judge Troy Nunley sentences Dana Williamson, a former chief of staff to California Governor Gavin Newsom, to two years in prison.", "SENT", 5, tone="hype"),
 C("Prosecutors had asked for thirty-seven months, CalMatters reported. The defense had asked for one year of house arrest and five years of probation. The judge gave her twenty-four months in prison.", "SENT", 6),
 G("The Justice Department says she must also pay seven hundred twenty-nine thousand, five hundred twenty-three dollars in restitution, for conspiring to commit bank fraud and wire fraud, filing a false tax return, and lying to a federal agent.", doc("sent", "U.S. ATTORNEY · DEC 10, 2026", "24 months · $729,523 restitution", SD), clips=("SENT", 2), at=0.55),
 C("At the center of the case is two hundred twenty-five thousand dollars, taken from a dormant campaign account and disguised as pay for a job that, prosecutors say, was never done.", "SENT", 4),
 G("How does a political insider who once ran a governor's staff end up here? And was twenty-four months the right number? This is the case, from the court record and the reporting.", dict(type="title", kicker="SWORN · CASE 031 · SENTENCED", title="The Conduit Scheme|Dana Williamson", sub="United States v. Williamson · Eastern District of California · 2:25-cr-00258"), clips=("SENT", 2), at=0.5),
 # ---- I THE INSIDER
 CH("I", "The Insider"),
 C("Dana Williamson was a political consultant and lobbyist from Carmichael, near Sacramento. She was fifty-three when she was charged. In December twenty twenty-two, the Justice Department says, she became chief of staff to another California elected official. News reports identified that official as Governor Gavin Newsom.", "IND", 5),
 C("Newsom was not charged. The people charged alongside her were Sean McCluskie, who had been chief of staff to a different public official, and Greg Campbell, a lobbyist. Both pleaded guilty.", "COD", 4),
 C("According to CalMatters, Williamson had earlier run the office of Governor Jerry Brown. Prosecutors say those who abuse positions of public trust for personal gain will be held accountable.", "IND", 4),
 C("Between February twenty twenty-two and September twenty twenty-four, the indictment says, the three of them ran what prosecutors call the Conduit Scheme.", "IND", 3),
 # ---- II THE CONDUIT
 CH("II", "The Conduit"),
 G("It begins in February twenty twenty-two. The indictment says Williamson, then working in public affairs and lobbying, met McCluskie. He wanted more money while continuing to work as chief of staff to a public official.", doc("meet", "INDICTMENT · PARAGRAPH 15", "“…more money while continuing to work as Chief of Staff…”", SI), clips=("IND", 2), at=0.5),
 C("Why did McCluskie want the money? The Justice Department says he wanted more income to support his bicoastal residences and expenses. At the time, the indictment says, he was a federal employee, chief of staff to a public official who had moved into a federal job.", "IND", 5),
 G("That official, the indictment says, had left state office for a federal appointment. Federal ethics rules barred him from campaigning, so his state campaign account went dormant. Its money was to be used only for basic account maintenance.", doc("dormant", "INDICTMENT · PARAGRAPHS 7–8", "A dormant campaign account", SI), clips=("IND", 2), at=0.5),
 C("News reports identified the official as Xavier Becerra, then the U.S. Health Secretary. Becerra was not charged. According to CalMatters, prosecutors considered him a victim.", "IND", 3),
 G("McCluskie and Williamson agreed, the indictment says, that Williamson would bill the dormant account seven thousand five hundred dollars a month for consulting. That money would help fund ten thousand dollar monthly payments to benefit McCluskie.", doc("agreed", "INDICTMENT · PARAGRAPH 16", "$7,500 billed · $10,000 paid out, every month", SI), clips=("IND", 2), at=0.5),
 G("The indictment says Williamson paid ten thousand dollars a month to a company controlled by Campbell. A payroll provider then paid it into McCluskie's bank account, disguised as income to his wife for work she supposedly did. The indictment says she did none.", doc("conduit", "INDICTMENT · PARAGRAPH 17", "“…did not do any work…”", SI), clips=("IND", 2), at=0.5),
 G("Here is the chart from the indictment. Money leaves the dormant campaign accounts. It passes through Williamson's company, or a second consultant's company, then Campbell's company, then a payroll provider. It ends in McCluskie's account.", doc("flow", "INDICTMENT · PARAGRAPH 19", "The flow of the money, as the grand jury drew it", SI), clips=("COD", 2), at=0.55),
 C("In late twenty twenty-two, as Williamson prepared to return to state government, the indictment says she arranged for another conspirator to take over her role. The Justice Department says she stayed involved in the operation and the concealment through twenty twenty-four.", "IND", 5),
 C("On paper, the payments were billed as consulting. The indictment says the invoices were false, and so were the campaign disclosures filed with the state. It says McCluskie even told his federal ethics office that his wife would be a communications consultant, wording Williamson supplied.", "COD", 6),
 G("In all, about two hundred twenty-five thousand dollars. From February twenty twenty-two to September twenty twenty-four.", dict(type="stat", kicker="THE CONDUIT SCHEME", value="$225,000", label="diverted from a dormant campaign account", src="U.S. Attorney's Office, E.D. Cal., Nov. 12, 2025 and May 14, 2026"), clips=("IND", 2), at=0.45),
 # ---- III THE COVER-UP
 CH("III", "The Cover-Up"),
 C("In January twenty twenty-four, the U.S. Attorney's Office served a civil subpoena on Williamson's business, about Paycheck Protection Program loans. Those were the pandemic relief loans for small businesses.", "IND", 4),
 G("On July thirtieth, twenty twenty-four, the indictment says, Williamson texted Campbell. Quote, \"On the contracts, I need 3, 2019, 2020, 2021, of the same.\" Campbell answered, \"On it.\"", doc("backdate", "INDICTMENT · COUNT 19, PARAGRAPH 14", "“…I need 3 (2019, 2020, 2021) of the same…”", SI), show="On July 30, 2024, the indictment says, Williamson texted Campbell: \"On the contracts, I need 3 (2019, 2020, 2021) of the same.\" Campbell answered, \"On it.\"", clips=("COD", 2), at=0.55),
 G("The contracts were created that day, the indictment says, and backdated to look as if they were signed in twenty nineteen, twenty twenty and twenty twenty-one. The next day, Williamson picked them up.", doc("backdated2", "INDICTMENT · COUNT 19, PARAGRAPHS 15, 17", "Contracts backdated to 2019, 2020, 2021", SI), clips=("IND", 2), at=0.5),
 G("Here is how the Justice Department's release describes that month. In July twenty twenty-four, Williamson met co-conspirators near the State Capitol to discuss winding down the operation. The F-B-I recorded the meeting.", doc("meeting", "U.S. ATTORNEY · DEC 10, 2026", "“The FBI recorded the meeting.”", SD), clips=("COD", 2), at=0.5),
 C("Prosecutors say that at that meeting she asked Campbell to create falsely backdated contracts, to support her eligibility for the loans and loan forgiveness.", "COD", 3),
 C("On November fourteenth, twenty twenty-four, F-B-I agents interviewed Williamson in Sacramento. She was told the interview was voluntary, and that lying to federal agents is a crime. Prosecutors say she lied anyway, about the payments, about the contracts, and about sharing state government information with former business associates.", "PLEA", 6),
 C("There is more. The Justice Department says Williamson gave confidential state government information to a former business associate on multiple occasions, and was recorded discussing strategies to avoid responding to a Public Records Act request, related to litigation involving a former client. The release says her lies were meant to hide those efforts to give former clients and associates an advantage in litigation against the state.", "PLEA", 6),
 # ---- IV THE TAX RETURNS
 CH("IV", "The Tax Returns", "PLEA"),
 G("Then the taxes. For twenty twenty-one, the indictment says, her company deducted about one hundred sixty thousand dollars as business expenses that were really personal. It lists a Chanel handbag and ring, a Fendi handbag and wallet, a private jet charter, and a luxury hotel stay. That is Count 20, one of the counts later dropped.", doc("chanel", "INDICTMENT · COUNT 20, PARAGRAPH 3", "Personal spending, deducted as business", SI), clips=("PLEA", 2), at=0.55),
 G("Over three tax years, twenty twenty-one to twenty twenty-three, the Justice Department says she claimed about one point seven million dollars in business deductions for personal spending. Food delivery. Vacations in Mexico and Santa Barbara. Private jets. Home goods. Even veterinary services.", doc("taxes", "U.S. ATTORNEY · DEC 10, 2026", "About $1.7 million in false deductions", SD), clips=("PLEA", 2), at=0.5),
 G("The tax loss was five hundred four thousand, five hundred twenty-three dollars. In her plea agreement, she agreed to pay all of it back.", dict(type="stat", kicker="FALSE TAX RETURNS · 2021–2023", value="$504,523", label="tax loss she agreed to repay the IRS", src="U.S. Attorney's Office, E.D. Cal., May 14, 2026"), clips=("PLEA", 2), at=0.45),
 # ---- V THE PLEA
 CH("V", "The Plea", "PLEA"),
 G("On November twelfth, twenty twenty-five, Williamson was arrested, and a twenty-three-count indictment was unsealed. The U.S. Attorney said it came from a political corruption investigation that began more than three years earlier.", doc("ind23", "U.S. ATTORNEY · NOV 12, 2025", "A 23-count indictment is unsealed", SD1), clips=("IND", 3), at=0.45),
 G("At that point, the charges were only allegations. Williamson was presumed innocent until proven guilty.", doc("presume", "U.S. ATTORNEY · NOV 12, 2025", "“…presumed innocent until and unless proven guilty…”", SD1), clips=("IND", 1), at=0.5),
 C("If convicted on every count, she faced up to twenty years in prison on each count of bank fraud and wire fraud. Up to five years on each count of conspiracy to obstruct and making false statements. And up to three years on each count of subscribing to a false tax return.", "IND", 5),
 C("Her co-defendants moved first. McCluskie pleaded guilty on November twentieth, twenty twenty-five. Campbell pleaded guilty on December fourth. Each faces up to five years in prison.", "COD", 4),
 C("On May fourteenth, twenty twenty-six, in Sacramento, Williamson pleaded guilty to three counts. Conspiracy to commit bank and wire fraud. Filing a false tax return. And making false statements to a federal agent. According to CalMatters, prosecutors agreed to drop twenty of the twenty-three charges.", "PLEA", 6),
 G("The plea carried a possible thirty years in prison on the fraud conspiracy count alone. She also agreed to repay the campaign and the I-R-S.", doc("plea", "U.S. ATTORNEY · MAY 14, 2026", "Guilty: bank and wire fraud conspiracy, false return, false statements", SD2), clips=("PLEA", 2), at=0.5),
 C("Her lawyer, McGregor Scott, said McCluskie told Williamson he had talked with Becerra and that everything was good to go, CalMatters reported. Scott said he had no direct knowledge of what the two men discussed. The indictment alleges McCluskie and Williamson misled the official.", "PLEA", 5),
 # ---- VI THE SENTENCE
 CH("VI", "The Sentence", "SENT"),
 C("U.S. Attorney Eric Grant said, quote, \"For years, Dana Williamson leveraged the access, influence, and authority entrusted to her for her own personal gain.\" The IRS Criminal Investigation said she abused positions of trust to commit fraud, conceal income and expenses through false tax filings, and then try to mislead investigators.", "SENT", 6),
 C("Back to the courtroom on Thursday. Prosecutor Michael Anderson, according to KMPH, told the judge, \"She believed she was above the law — untouchable.\" The government asked for thirty-seven months.", "SENT", 5),
 C("Her lawyer, McGregor Scott, said, according to KMPH, \"My client's desire was genuinely driven by an attempt to help a friend.\" The defense asked for one year of house arrest and five years of probation, CalMatters reported. Former Governor Jerry Brown wrote a letter for her. KMPH quotes it, \"I strongly believe that she has much more to contribute to her community.\"", "SENT", 7),
 C("Williamson told the judge, KMPH reported, \"I take full and complete responsibility.\" And, according to CalMatters, she called it \"the biggest mistake of my life.\"", "SENT", 4),
 C("Judge Nunley said, according to KMPH, \"Those acts do erode public confidence in government.\" And, as CalMatters reported, \"Sometimes people fly too close to the sun.\" He added, \"I think you believed you could fix any problem anybody had, by any means necessary.\"", "SENT", 6),
 G("The sentence. Twenty-four months in federal prison. Three years of supervised release. And seven hundred twenty-nine thousand, five hundred twenty-three dollars in restitution.", dict(type="verdict", kicker="UNITED STATES v. WILLIAMSON", stamp="SENTENCED", big="24 MONTHS", sub="3 years supervised release · $729,523 restitution", neutral=False), clips=("SENT", 2), at=0.5),
 C("She is to surrender on January twenty-first. She asked to serve her sentence at the federal medical center in Fort Worth, Texas, citing her medical needs.", "SENT", 4),
 C("Sean McCluskie is due to be sentenced on April twenty-second, twenty twenty-seven. Greg Campbell has a status hearing on sentencing on December seventeenth. Becerra was not charged.", "SENT", 4),
 C("So here are the numbers. Two hundred twenty-five thousand dollars diverted. About one point seven million in false deductions. Thirty-seven months requested. Twenty-four months given.", "SENT", 5, tone="hype"),
 G("Prosecutors asked for thirty-seven months, according to CalMatters. The defense asked for house arrest and probation. The judge landed in between. Where would you have landed? Tell us in the comments.", dict(type="end")),
]
def _fx(t):
    for a, b in [("F-B-I", "FBI"), ("I-R-S", "IRS"), ("seven hundred twenty-nine thousand, five hundred twenty-three dollars", "$729,523"), ("two hundred twenty-five thousand dollars", "$225,000"), ("seven thousand five hundred dollars", "$7,500"), ("ten thousand dollars", "$10,000"), ("ten thousand dollar", "$10,000"), ("about one hundred sixty thousand dollars", "about $160,000"), ("one point seven million dollars", "$1.7 million"), ("one point seven million", "$1.7 million"), ("about five hundred four thousand dollars", "about $504,523"), ("seven hundred twenty-nine thousand dollars", "$729,523"), ("twenty twenty-two", "2022"), ("twenty twenty-three", "2023"), ("twenty twenty-four", "2024"), ("twenty twenty-five", "2025"), ("twenty twenty-six", "2026"), ("twenty twenty-one", "2021"), ("twenty twenty,", "2020,"), ("twenty twenty and", "2020 and"), ("twenty nineteen", "2019"), ("thirty-seven months", "37 months"), ("seven hundred twenty-nine thousand, five hundred twenty-three dollars", "$729,523"), ("five hundred four thousand, five hundred twenty-three dollars", "$504,523"), ("April twenty-second, twenty twenty-seven", "April 22, 2027"), ("Thirty-seven months requested", "37 months requested"), ("Twenty-four months given", "24 months given"), ("Two hundred twenty-five thousand dollars diverted", "$225,000 diverted"), ("Twenty-four months in federal prison", "24 months in federal prison"), ("Three years of supervised", "3 years of supervised"), ("twenty-four months", "24 months"), ("twenty-three-count", "23-count"), ("twenty of the twenty-three", "20 of the 23"), ("thirty years", "30 years"), ("fifty-three", "53"), ("December tenth", "December 10"), ("November twelfth", "November 12"), ("November twentieth", "November 20"), ("November fourteenth", "November 14"), ("December fourth", "December 4"), ("December seventeenth", "December 17"), ("May fourteenth", "May 14"), ("July thirtieth", "July 30"), ("January twenty-first", "January 21"), ("April twenty-second", "April 22"), ("three years", "3 years"), ("Three years", "3 years")]:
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
json.dump({"label": "SWORN 031 · DANA WILLIAMSON, THE CONDUIT SCHEME", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
