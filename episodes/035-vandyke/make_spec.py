#!/usr/bin/env python3
"""Episode 035 — Gannon Van Dyke: convicted of wire fraud Dec 18, 2026 (S.D.N.Y., Polymarket bets on the Maduro raid).
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = json.load(open(os.path.join(HERE, "footage_pool_a.json"))) + json.load(open(os.path.join(HERE, "footage_pool_b.json"))) + json.load(open(os.path.join(HERE, "footage_pool_c.json"))) + json.load(open(os.path.join(HERE, "footage_pool_d.json")))
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
SI = "U.S. Attorney's Office, S.D.N.Y., release, Apr. 23, 2026"
SD = "U.S. Attorney's Office, S.D.N.Y., statement, Dec. 18, 2026"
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
    for n in names: byw.setdefault((int(n.rsplit("_", 1)[1][1:]) + {"b":10,"c":20,"d":30}[n.rsplit("_", 1)[1][0]]) if not n.rsplit("_", 1)[1].isdigit() else int(n.rsplit("_", 1)[1]), []).append(n)
    out = []
    for w in sorted(byw): out += byw[w]
    return out
POOLS = {k: mkpool(k) for k in ("RAID", "CASE", "MARKET")}; CUR = {k: 0 for k in POOLS}
def cap(n):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    return CL[n] - ptr[n] - 0.2
SRCUSE = {}
def nx(k, n):
    # least-used source first (max variety), preferring pool k; never wrap a clip to 0.0
    r = []
    for _ in range(n):
        best = None
        for pk in [k] + [x for x in ("RAID", "CASE", "MARKET") if x != k]:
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
 C("Friday, December eighteenth, twenty twenty-six. A federal courtroom in Manhattan. After more than twelve hours of deliberations, a jury reaches a verdict on a Special Forces soldier.", "CASE", 5, tone="hype"),
 C("Master Sergeant Gannon Van Dyke bet about thirty-three thousand dollars on Polymarket that Nicolas Maduro would be out of power, according to prosecutors, and made more than four hundred thousand.", "CASE", 5),
 C("The jury convicted him of one count of wire fraud. And it acquitted him of the other four counts.", "CASE", 4, tone="hype"),
 C("Federal prosecutors had charged a soldier with using government information to trade on a prediction market, where people bet real money on the outcome of events. Now a jury had to decide whether what he did was a crime, and which one.", "CASE", 5),
 G("The government says he knew, because he helped plan the raid. His lawyer says the jury cleared him on four of five counts. This is the case, from the indictment, the Justice Department, and the reporting.", dict(type="title", kicker="SWORN · CASE 035 · CONVICTED ON ONE COUNT", title="The Soldier Who Bet on the Raid", sub="U.S. v. Van Dyke · Southern District of New York"), clips=("CASE", 2), at=0.55),
 # ---- I THE OPERATION
 CH("I", "The Operation", "RAID"),
 C("In the predawn hours of January third, twenty twenty-six, U.S. special forces captured Venezuelan President Nicolas Maduro and his wife in Caracas, the indictment says. The indictment calls it Operation Absolute Resolve.", "RAID", 5),
 C("President Trump announced it that morning, saying Maduro had been captured and flown out of the country, as CBS News reported.", "RAID", 4, tone="hype"),
 C("The Justice Department says one soldier had been inside the planning. Gannon Ken Van Dyke, thirty-eight, of Fayetteville, North Carolina.", "RAID", 4),
 G("According to the indictment, he had been an active-duty soldier since two thousand eight, and a Master Sergeant with Army Special Forces since at least twenty twenty-three. He was stationed at Fort Bragg.", doc("ind_p2", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 2 · ARMY SERVICE", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("RAID", 1), at=0.6),
 G("On December eighth, twenty twenty-five, the indictment says, he signed a nondisclosure agreement for Western Hemisphere operations, promising to, quote, never divulge, publish, or reveal, any classified or sensitive information.", doc("ind_nda", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 4 · NONDISCLOSURE AGREEMENT", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("RAID", 1), at=0.65),
 G("It was not the first such promise. In September twenty eighteen, the indictment says, he signed a Sensitive Compartmented Information agreement, acknowledging the government had placed, quote, special confidence and trust, in him.", doc("ind_nda", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 3-4 · THE AGREEMENTS", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("RAID", 1), at=0.65),
 G("In November twenty twenty-five, the indictment says, he uploaded to his Google account a screenshot of a Google A-I answer. It said special operations divisions hold, quote, numerous classified files, records, and operational details that are not available to the public.", doc("ind_ai", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 6 · A SCREENSHOT IN HIS GOOGLE ACCOUNT", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("RAID", 1), at=0.65),
 G("Starting around December eighth, twenty twenty-five, the Justice Department says, and continuing through at least January sixth, he was involved in planning and executing Operation Absolute Resolve. All of that is the government's allegation.", doc("apr_ops", "U.S. ATTORNEY · APR 23, 2026", "WHAT THE GOVERNMENT ALLEGED", SI), clips=("RAID", 1), at=0.6),
 # ---- II THE BETS
 CH("II", "The Bets", "MARKET"),
 C("Polymarket is a prediction marketplace. Users buy yes or no shares in an event, and a share on the right side pays one dollar.", "MARKET", 4),
 C("In the fall of twenty twenty-five, the indictment says, Polymarket listed contracts on whether Maduro would be out of power by dates including January thirty-first, twenty twenty-six.", "MARKET", 4),
 C("Each market is a yes or no question. A yes share costs somewhere between zero and a dollar, and the price is the crowd's estimate of the odds. If you buy at nine cents and you are right, that share pays a dollar.", "MARKET", 5),
 G("On or about December twenty-sixth, the indictment says, Van Dyke created a Polymarket account. He used a virtual private network, a VPN, that connected through an exit point in a foreign country.", doc("ind_p5", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 10 · THE ACCOUNT AND THE VPN", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("MARKET", 1), at=0.6),
 G("Between December twenty-seventh and the night of January second, the Justice Department says, he made about thirteen bets, all on the yes side, on Maduro and Venezuela markets.", doc("apr_bets", "U.S. ATTORNEY · APR 23, 2026", "THIRTEEN BETS · DEC 27 TO JAN 2", SI), clips=("CASE", 1), at=0.55),
 C("They included Maduro out by January thirty-first, and U.S. forces in Venezuela by January thirty-first. The last bet came at about nine fifty-eight on the night of January second, the indictment says.", "MARKET", 4),
 C("Here is what that looks like in the indictment. On December thirtieth, he bought about thirteen thousand, seven hundred sixty-nine yes shares of Maduro out by January thirty-first, at an average of about nine cents each. The cost, about twelve hundred thirty-eight dollars.", "MARKET", 5, show="On December 30, he bought about 13,769 yes shares of Maduro out by January 31, at an average of about nine cents each. The cost, about $1,238."),
 C("On January first, the indictment says, he put in about six thousand one hundred dollars more, at prices of six and seven cents a share. On the morning of January second, about six thousand, one hundred fifty dollars more.", "MARKET", 4),
 C("And that evening, the indictment says, he bought three more times, for about six thousand, seven thousand, and seven thousand two hundred dollars. The last order went in at about nine fifty-eight at night. Less than seven hours before Trump announced the raid, according to the indictment.", "MARKET", 5, tone="hype"),
 G("The release puts the total he wagered at about thirty-three thousand dollars, though the indictment's own figure is about thirty-four thousand, and CBS News reported thirty-two thousand. The indictment alleges the same trades earned him a profit of about four hundred nine thousand, eight hundred eighty-one dollars.", dict(type="stat", kicker="U.S. ATTORNEY RELEASE · APR 23, 2026 · ALLEGED", value="$409,881", label="alleged profit · bet total about $33,000 per the release (indictment: about $33,900; CBS: $32,000)", src=SI), clips=("RAID", 1), at=0.6),
 C("Hours later, the raid happened. And after the President's announcement, the indictment says, Polymarket resolved several Maduro-related contracts to yes.", "RAID", 3, tone="hype"),
 G("The indictment gives a timestamp for the announcement, four twenty-one in the morning, Eastern time. And one more, at five forty-five. A photograph of Van Dyke, it says, taken on what appears to be the deck of a ship at sunrise, in military fatigues, holding a rifle.", doc("ind_ship", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPHS 13-14 · JANUARY 3, 2026", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("RAID", 1), at=0.6),
 C("CBS News reported prosecutors said he made more than anyone else who bet on Maduro's future.", "CASE", 3),
 # ---- III THE CASH-OUT
 CH("III", "The Cash-Out", "CASE"),
 G("The same day, January third, the indictment says, he withdrew most of the money from Polymarket and sent about four hundred thirty-eight thousand dollars in crypto to a foreign cryptocurrency vault.", doc("ind_vault", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 16 · WHERE THE MONEY WENT · ALLEGED", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("CASE", 1), at=0.6),
 C("On January sixteenth, the indictment says, about four hundred forty-four thousand dollars moved from the vault to his exchange account, and then into a new brokerage account.", "CASE", 4),
 G("By April twenty-first, the indictment says, that brokerage account held about four hundred fifteen thousand dollars, which prosecutors described as traceable to his Polymarket trades.", dict(type="stat", kicker="INDICTMENT · PARAGRAPH 16 · ALLEGED", value="$415,511", label="brokerage balance as of Apr. 21, 2026, per the indictment", src="S.D.N.Y. indictment, unsealed Apr. 23, 2026"), clips=("RAID", 1), at=0.6),
 C("Then the news broke. Reports of unusual trading in Maduro contracts appeared in the press and on social media.", "CASE", 3),
 G("On January sixth, the Justice Department says, he asked Polymarket to delete his account, falsely claiming he had lost access to the email address tied to it.", doc("ind_del", "INDICTMENT · U.S. v. VAN DYKE", "PARAGRAPH 17 · THE DELETION REQUEST", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("CASE", 1), at=0.6),
 C("That same day, it says, he changed the email on his crypto account to an address not in his name, one created on December fourteenth.", "CASE", 3),
 # ---- IV THE CHARGES
 CH("IV", "The Charges", "CASE"),
 C("Polymarket flagged the trading and reported it to the government, CBS News reported. On April twenty-third, the indictment was unsealed in Manhattan.", "CASE", 4),
 G("Five counts. Three under the Commodity Exchange Act. One count of wire fraud. And one count of an unlawful monetary transaction.", doc("apr_counts", "U.S. ATTORNEY · APR 23, 2026", "THE FIVE COUNTS · ALLEGED", SI), clips=("CASE", 1), at=0.6),
 G("Count Four is the one the jury would convict on. It charges wire fraud, alleging he knew he had, quote, material nonpublic information subject to a duty of confidentiality, and used it to execute commodities transactions to obtain money in breach of his duties.", doc("ind_c4", "INDICTMENT · U.S. v. VAN DYKE", "COUNT FOUR · WIRE FRAUD · ALLEGED", "S.D.N.Y. indictment, unsealed Apr. 23, 2026 · allegations"), clips=("CASE", 1), at=0.6),
 C("Count Five charged a monetary transaction. The indictment says that on January twenty-second he wired about three hundred thousand dollars derived from the wire fraud offense in Count Four.", "CASE", 4),
 C("Then-U.S. Attorney Jay Clayton said, quote, Prediction markets are not a haven for using misappropriated confidential or classified information for personal gain. He said that when the charges were announced. The release said every fact described should be treated as an allegation.", "CASE", 5),
 C("Wire fraud carries up to twenty years. Each of the other counts carries up to ten. The release said any sentence would be decided by the judge. The case was assigned to U.S. District Judge Margaret Garnett.", "CASE", 4),
 C("The Commodity Futures Trading Commission announced a parallel action against him the same day, according to a Skadden legal alert.", "MARKET", 3),
 C("In October, CBS News reported on a memo from Defense Secretary Pete Hegseth banning Defense Department personnel from using nonpublic information to bet on U.S. military operations.", "MARKET", 4),
 C("Courthouse News reported that Van Dyke pleaded not guilty. CBS News said he has been free on bail since the charges.", "CASE", 3),
 # ---- V THE TRIAL
 CH("V", "The Trial", "CASE"),
 C("The trial ran about two weeks, iGaming Business reported. Several Special Forces witnesses testified under aliases, some of them in wigs or fake facial hair.", "CASE", 4),
 C("Prosecutors argued that his role gave him an enormous advantage over the public. Courthouse News reported they said he was a lead communication specialist, and was aboard the U.S.S. Iwo Jima in the weeks before the raid.", "CASE", 5),
 C("Assistant U.S. Attorney Ryan Finkel told the jury, quote, Public service is not a get-rich scheme. That is according to CBS News.", "CASE", 3, tone="hype"),
 C("Van Dyke took the stand for two days, CBS News reported. The Associated Press reported he testified that he thought it was gambling, did not think the bets were illegal, and did not use secrets he knew because of his clearance.", "CASE", 5),
 C("Courthouse News reported he said he relied on his own research, news reports and social media, and that Maduro being out by January thirty-first was, quote, the most likely thing to happen.", "CASE", 5),
 C("iGaming Business reported he said two media reports from December twenty twenty-five informed his trades. He also said, per the Financial Times as cited by Law Commentary, that he did not trade after the capture but before the announcement because he already knew the outcome.", "CASE", 5),
 C("A Polymarket spokesperson told Courthouse News the company uses a surveillance system called Polygraph, and works with law enforcement on suspicious trading.", "MARKET", 4),
 C("He also said that seeing media reports about his account after the raid felt, quote, like a punch in the face, CBS News reported.", "CASE", 3),
 C("According to Law Commentary, his lawyer Zach Intrater questioned whether Van Dyke knew he was breaking federal law, and noted the Army and the Pentagon adopted prediction market restrictions after the bets.", "CASE", 4),
 # ---- VI THE VERDICT
 CH("VI", "The Verdict", "CASE"),
 C("The jury deliberated more than twelve hours, iGaming Business reported. On Friday afternoon, the judge dismissed a juror, an alternate took the seat, and deliberations restarted.", "CASE", 4),
 C("Then, the verdict. Guilty on the wire fraud count.", "CASE", 3, tone="hype"),
 G("Not guilty on the other four. Unlawful use of confidential government information. Theft of nonpublic government information. Commodities fraud. And the monetary transaction count.", dict(type="verdict", kicker="UNITED STATES v. VAN DYKE · S.D.N.Y.", stamp="CONVICTED · 1 OF 5 COUNTS", big="Wire fraud", sub="Acquitted on the other four counts · Dec. 18, 2026", neutral=True), clips=("CASE", 2), at=0.55),
 C("Why the split? Law Commentary reported that some jurors told the A-P that questions about whether prosecutors could bring certain charges in New York influenced their acquittals, since the bets were placed aboard a ship.", "CASE", 5),
 C("Law Commentary also reported that the three acquitted Commodity Exchange Act counts required jurors to decide whether the Polymarket contracts were swaps. The wire fraud count did not.", "MARKET", 4),
 G("Deputy U.S. Attorney Sean Buckley said, quote, The integrity of our markets depends on a level playing field. That is the prosecutors' description of the case. The jury acquitted on the counts charging use or theft of government information.", doc("dec_stmt", "U.S. ATTORNEY · DEC 18, 2026", "STATEMENT ON THE CONVICTION", SD), clips=("CASE", 1), at=0.65),
 C("Defense attorney Mark Geragos said, quote, We are enormously gratified that the jury found Gannon not guilty on four of five counts.", "CASE", 3),
 C("CBS News reported that Van Dyke remains in the Army, though he is no longer with the special forces unit. A federal conviction does not by itself reveal what the Army will do next. That is not in the record yet.", "CASE", 4),
 C("Van Dyke was thirty-eight when charged. The wire fraud count carries up to twenty years, though Law Commentary says the actual sentence could be considerably shorter. Law Commentary also reports sentencing is set for June twenty-fifth, twenty twenty-seven, before Judge Garnett.", "CASE", 5, tone="hype"),
 C("So the numbers. About thirty-three thousand dollars bet. About four hundred nine thousand dollars in alleged profit. One conviction. Four acquittals. And up to twenty years.", "CASE", 5, tone="hype"),
 G("Prosecutors say a soldier who helped plan the raid placed bets on it. A jury convicted him on one count and cleared him on four. Was that the right verdict? Tell us in the comments.", dict(type="end"), clips=("CASE", 1), at=0.4),
]
def _fx(t):
    for a, b in [("A-P", "AP"), ("U.S.S.", "USS"), ("twenty twenty-three", "2023"), ("twenty twenty-five", "2025"), ("twenty twenty-six", "2026"), ("twenty twenty-seven", "2027"), ("two thousand eight", "2008"),
      ("about thirty-three thousand dollars", "about $33,000"), ("more than four hundred thousand dollars", "more than $400,000"), ("four hundred nine thousand, eight hundred eighty-one dollars", "$409,881"),
      ("four hundred nine thousand dollars", "$409,000"), ("about four hundred thirty-eight thousand dollars", "about $438,000"), ("about four hundred forty-four thousand dollars", "about $444,000"),
      ("about four hundred fifteen thousand dollars", "about $415,000"), ("up to twenty years", "up to 20 years"), ("twelve hours", "12 hours"), ("nine fifty-eight", "9:58"),
      ("thirty-eight", "38"), ("about thirty-four thousand", "about $34,000"), ("thirty-two thousand", "$32,000"), ("six thousand, one hundred fifty dollars", "$6,150"), ("twelve hundred thirty-eight dollars", "$1,238"), ("Five counts", "5 counts"), ("one dollar", "$1"), ("ten. The", "10. The")]:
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
json.dump({"label": "SWORN 035 · GANNON VAN DYKE, THE SOLDIER WHO BET ON THE RAID", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
