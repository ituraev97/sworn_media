#!/usr/bin/env python3
"""Episode 030 — Emmanuel Clase / Luis Ortiz: convicted Dec 7, 2026 (E.D.N.Y., 25-cr-346, Judge Matsumoto). Pitch-rigging / sports-betting fraud.
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaway after the graphic), "C" list of clip names cut into <= ~8 s shots."""
import json, os, re, subprocess, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
SI = "Indictment, U.S. v. Clase de la Cruz and Ortiz Ribera, No. 1:25-cr-00346 (E.D.N.Y.), Dkt. 1, filed Nov. 5, 2025"
SD = "U.S. Attorney's Office, E.D.N.Y. release, Nov. 9, 2025 (re-typeset)"
def doc(key, kicker, title, src, pan=None):
    img, a, b = HL[key]
    if pan is None:
        c = a + (b - a) / 2; pan = [max(0.0, round(c - 0.22, 3)), max(0.0, round(c - 0.16, 3))]
    return dict(type="doc", img=f"img/{img}.jpg", pan=pan, hl=[0.0, a, 1.0, round(b - a, 4)], kicker=kicker, title=title, src=src)
LB = {
 "espn_indict": "Source: ESPN · video posted Nov 10, 2025",
 "espnmlb_indict": "Source: ESPN MLB · video posted Nov 10, 2025",
 "espnmlb_plea": "Source: ESPN MLB · video posted Nov 12, 2025",
 "nbc_indict": "Source: NBC News · video posted Nov 10, 2025",
 "nbc_verdict": "Source: NBC News · verdict-day video posted Dec 7, 2026",
 "cbs_verdict": "Source: CBS News · verdict-day video posted Dec 7, 2026",
 "abc_verdict": "Source: ABC News · verdict-day video posted Dec 7, 2026",
 "abc_trial": "Source: ABC News · video posted Nov 5, 2026 (trial underway)",
 "fox_verdict": "Source: LiveNOW from FOX · video posted Dec 8, 2026",
 "fox_indict": "Source: LiveNOW from FOX · video posted Nov 11, 2025",
 "nn_trialdate": "Source: NewsNation · video posted Dec 2, 2025",
 "ap_trial": "Source: AP Archive · video posted Nov 7, 2026",
 "ap_trialdate": "Source: AP Archive · video posted Dec 7, 2025",
 "ap_arrive": "Source: AP Archive · hearing arrival, video posted Dec 7, 2025",
 "ap_spring": "Source: AP Archive · video posted Feb 23, 2026",
 "wkyc_verdict": "Source: WKYC Channel 3 · video posted Dec 7, 2026",
 "nbcla_verdict": "Source: NBC Los Angeles · video posted Dec 7, 2026",
 "news5_indict": "Source: News 5 Cleveland · video posted Nov 10, 2025",
 "news5_verdict": "Source: News 5 Cleveland · video posted Dec 7, 2026",
 "wlwt_indict": "Source: WLWT · video posted Nov 10, 2025",
 "wins_trialdate": "Source: 1010 WINS · video posted Dec 2, 2025",
 "tmz_arrest": "Source: TMZ · video posted Nov 14, 2025",
}
def label(n):
    for k, v in sorted(LB.items(), key=lambda kv: -len(kv[0])):
        if n.startswith(k): return v
    raise SystemExit("no label for " + n)
PLAN = {}
_t = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
for f in ("clips1.json", "clips2.json", "clips3.json"):
    for _c in json.load(open(os.path.join(HERE, f))): PLAN[_c["name"]] = _t(_c["end"]) - _t(_c["start"])
def clen(n):
    if not os.path.exists(f"{W}/footage/{n}.mp4"): return float(PLAN[n])
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{W}/footage/{n}.mp4"], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)
CL = {}; ptr = {}
START = json.load(open(os.path.join(HERE, "starts.json"))) if os.path.exists(os.path.join(HERE, "starts.json")) else {}
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
def take(n, d):
    if n not in CL: CL[n] = clen(n); ptr[n] = START.get(n, 0.0)
    a = ptr[n]
    if a + d > CL[n] - 0.2: a = START.get(n, 0.0)
    ptr[n] = a + d + 0.5
    return round(a, 2)
def clipscene(n, d): return {"type": "clip", "file": f"footage/{n}.mp4", "from": take(n, d + 0.6), "label": label(n)}
def have(names):
    ok = [n for n in names if n not in SKIP and (os.path.exists(f"{W}/footage/{n}.mp4") or not os.path.isdir(f"{W}/footage"))]
    return ok or list(names)
def L(say, kind, payload, show=None, tone="normal", clips=None, at=0.5): return (say, kind, payload, show, tone, clips, at)
C = lambda say, *names, show=None, tone="normal": L(say, "C", list(names), show, tone)
G = lambda say, scene, show=None, tone="normal", clips=None, at=0.5: L(say, "G", scene, show, tone, clips, at)
def pool(prefix, n, extra=()): return [f"{prefix}_{i:02d}" for i in range(1, n + 1)] + list(extra)
VERD = pool("nbc_verdict", 3) + pool("cbs_verdict", 2) + pool("abc_verdict", 1) + pool("wkyc_verdict", 1) + pool("nbcla_verdict", 1) + pool("news5_verdict", 1) + pool("fox_verdict", 5)
VERDX = pool("fox_verdict_x", 6)
IND = pool("espn_indict", 7) + pool("nbc_indict", 3) + pool("espnmlb_indict", 3) + pool("fox_indict", 3) + pool("news5_indict", 2) + pool("wlwt_indict", 2) + pool("tmz_arrest", 1) + pool("espn_indict_x", 2) + pool("fox_indict_x", 4)
PRE = pool("espnmlb_plea", 3) + pool("ap_arrive", 1) + pool("ap_trialdate", 2) + pool("nn_trialdate", 2) + pool("wins_trialdate", 1)
TRI = pool("abc_trial", 2) + pool("ap_trial", 2) + pool("ap_spring", 2)
POOLS = {'VERD': VERD, 'VERDX': VERDX, 'IND': IND, 'PRE': PRE, 'TRI': TRI}; CUR = {k: 0 for k in POOLS}
def nx(k, n):
    p = POOLS[k]; r = []
    for _ in range(n): r.append(p[CUR[k] % len(p)]); CUR[k] += 1
    return r
lines = [
 # ---- COLD OPEN
 C("December seventh, twenty twenty-six. A federal jury in Brooklyn finds Cleveland Guardians pitcher Emmanuel Clase guilty on all four counts. Wire fraud conspiracy. Honest services wire fraud conspiracy. Conspiracy to influence sporting contests by bribery. And money laundering conspiracy.", *nx('VERD', 5), tone="hype"),
 C("His teammate, Luis Ortiz, is found guilty on one count, money laundering conspiracy. The jury finds him not guilty on the other three. Prosecutors had said the pitchers threw pitches into the dirt on purpose, so that bettors could win.", *nx('VERD', 6)),
 G("Here is how the grand jury's indictment opens. It says the two pitchers \"conspired with bettors to rig pitches in professional baseball games.\" The jury has now convicted Clase on every count that charged it.", doc("intro", "INDICTMENT · UNSEALED NOV 9, 2025", "“…conspired with bettors to rig pitches…”", SI), clips=nx('VERD', 2), at=0.55),
 G("How do you rig a pitch? Who paid? And what did the jury hear? This is the case, from the court record.", dict(type="title", kicker="SWORN · CASE 030 · CONVICTED", title="Pitches in the Dirt|Clase and Ortiz", sub="United States v. Clase de la Cruz and Ortiz Ribera · Eastern District of New York"), clips=nx('VERDX', 2), at=0.4),
 # ---- I THE CLOSER
 G("Chapter one. The closer.", dict(type="chapter", n="I", title="The Closer")),
 C("Emmanuel Clase was one of the best relief pitchers in baseball. ESPN describes him as a three-time All-Star and a two-time winner of the Mariano Rivera Award, given to the league's top reliever. A closer is the pitcher who comes in at the end to finish a close game.", *nx('IND', 4)),
 C("He was a star, and he was paid like one. ESPN reported that he had earned more than thirteen million dollars in a seven-year career. Then, in July twenty twenty-five, the F-B-I took his phone.", *nx('IND', 4)),
 G("On November ninth, twenty twenty-five, the U.S. Attorney's Office in Brooklyn announced an indictment. Clase and Ortiz were charged with wire fraud conspiracy, honest services wire fraud conspiracy, conspiracy to influence sporting contests by bribery, and money laundering conspiracy.", doc("head", "U.S. ATTORNEY · EASTERN DISTRICT OF NEW YORK · NOV 9, 2025", "Two MLB players charged", SD), clips=nx('IND', 2), at=0.5),
 C("Ortiz was arrested that day in Boston. The release said Clase was not in U.S. custody. Both men pleaded not guilty. Both were free on bond when the jury came back.", *nx('PRE', 5)),
 # ---- II THE PITCHES
 G("Chapter two. The pitches.", dict(type="chapter", n="II", title="The Pitches")),
 G("How can anyone bet on one pitch? Sportsbooks offer proposition bets, called prop bets, on single moments inside a game. The indictment says the betting platforms offered wagers on whether a pitch would be a ball, and on whether it would be faster or slower than a set speed, such as ninety-four point nine five miles an hour.", doc("mets", "INDICTMENT · PARAGRAPH 15", "“…faster than 94.95 mph”", SI), clips=nx('IND', 3), at=0.45),
 G("The indictment says that, beginning in or around May twenty twenty-three, Clase agreed in advance with a bettor on specific pitches. Usually, it says, they agreed he would throw balls instead of strikes, and slower sliders instead of faster cutters. Often, the first pitch of an at-bat.", doc("agreed", "INDICTMENT · PARAGRAPH 14", "Balls, not strikes. Sliders, not cutters.", SI), clips=nx('IND', 3), at=0.45),
 G("Here is one example the indictment gives. June third, twenty twenty-three, against the Minnesota Twins. After advance information from Clase, it says, bettors won about thirty-eight thousand dollars. The indictment includes a video screenshot of the pitch, with the ball in a red box. It says Clase threw it slower than ninety-four point nine five and into the dirt, well before home plate.", doc("twins", "INDICTMENT · PARAGRAPH 16", "Twins game, June 3, 2023: about $38,000 won", SI), clips=nx('IND', 2), at=0.55),
 G("Four days later, June seventh, against the Boston Red Sox: about fifty-eight thousand dollars. Again a pitch low in the dirt, again a screenshot with the ball boxed in red.", doc("redsox", "INDICTMENT · PARAGRAPH 17", "Red Sox game, June 7, 2023: about $58,000 won", SI), clips=nx('IND', 2), at=0.55),
 C("Prosecutors told the jury the bets were small and specific, and that they won far more often than chance would suggest. Sportsbook records, they said, showed the bettors raising their stakes on Clase's pitches.", *nx('IND', 4)),
 G("The indictment also describes parlays, bets that combine several wagers into one. It says one bettor placed about sixteen parlay bets in which one leg was that eight specific Clase pitches would be a ball. About seven of the eight pitches came in. The eighth failed only because the batter swung.", doc("parlay", "INDICTMENT · PARAGRAPH 26", "Eight pitches, seven came in", SI), clips=nx('IND', 2), at=0.5),
 C("Some of the contact happened during games, which MLB rules forbid. The indictment says that on May seventeenth, twenty twenty-five, at about eight twenty-four in the evening, Clase texted a bettor asking if he was ready. The bettor answered, \"But of course.\" About ten minutes later, it says, bettors won about ten thousand dollars on a pitch Clase threw low into the dirt.", *nx('IND', 3)),
 C("What happened at Citi Field in New York on May nineteenth, twenty twenty-three, was shown to the jury, according to reporting from the courtroom. Prosecutors said Clase had given friends tickets, and that on the first pitch of extra innings he threw a cutter that was called a ball. Bettors, the indictment says, won about twenty-seven thousand dollars.", *nx('TRI', 3)),
 # ---- III THE MONEY
 G("Chapter three. The money.", dict(type="chapter", n="III", title="The Money")),
 G("In April twenty twenty-five, the indictment says, Clase began asking for bribes and kickbacks. The next day, on April thirteenth, it says, he asked a bettor by text whether the bettor had been able to wager anything, and told him to send some of the winnings to the Dominican Republic.", doc("apr12img", "INDICTMENT · PARAGRAPHS 18–19", "April 12, 2025: about $15,000 won", SI), clips=nx('IND', 2), at=0.5),
 G("The indictment quotes Clase's instruction, translated from Spanish. \"Send it as if it were someone else.\" And it says he told the bettor the money was \"for repairs at the country house.\"", doc("sendit", "INDICTMENT · PARAGRAPH 19 · TRANSLATED FROM SPANISH", "“…as if it were someone else.”", SI), clips=nx('IND', 2), at=0.55, tone="hype"),
 G("In total, the Justice Department said, the pitches Clase rigged let his co-conspirator bettors win at least four hundred thousand dollars in fraudulent wagers. The bettors defrauded the sportsbooks, prosecutors said. The sportsbooks were the victims, along with the league and the team.", doc("total", "U.S. ATTORNEY · NOV 9, 2025", "“…at least $400,000 in fraudulent wagers.”", SD), clips=nx('IND', 2), at=0.5),
 # ---- IV THE SECOND PITCHER
 G("Chapter four. The second pitcher.", dict(type="chapter", n="IV", title="The Second Pitcher")),
 C("In June twenty twenty-five, the indictment says, Luis Ortiz, a starting pitcher, joined in. Prosecutors said he agreed with Clase to throw a ball on a first pitch in exchange for about five thousand dollars, and that Clase was to get another five thousand dollars for arranging it.", *nx('TRI', 3)),
 G("The indictment says that on June fifteenth, against the Seattle Mariners, that pitch was a ball. Bettors wagered about thirteen thousand dollars and were paid about twenty-six thousand.", doc("june15", "INDICTMENT · PARAGRAPHS 31–33", "June 15, 2025: Ortiz's first pitch of the second inning", SI), clips=nx('TRI', 2), at=0.5),
 G("A few days later, the indictment says, Clase sent Ortiz an audio message about how to explain the money. It quotes him, translated from Spanish. \"Tell him that this is payment for a horse. Payment for a horse. You got that?\" It says Ortiz answered, \"Okay, perfect.\"", doc("horse", "INDICTMENT · PARAGRAPH 36 · TRANSLATED FROM SPANISH", "“Payment for a horse.”", SI), clips=nx('IND', 2), at=0.55),
 G("The indictment says that on June twenty-seventh, bank security cameras captured Clase withdrawing about fifty thousand dollars in cash. It says he gave about fifteen thousand to a bettor, who deposited it back at the same branch about an hour later. That night, against the St. Louis Cardinals, Ortiz threw a ball in the dirt.", doc("bank", "INDICTMENT · PARAGRAPH 38", "Bank cameras, June 27, 2025: $50,000 in cash", SI), clips=nx('TRI', 1) + nx('IND', 2), at=0.5),
 G("The indictment says bettors wagered about eighteen thousand dollars that the pitch would be a ball, and were paid about thirty-seven thousand. It shows a screenshot of the pitch, which Ortiz threw into the ground far from the strike zone. In all, prosecutors said, the bettors won at least sixty thousand dollars on Ortiz's two pitches.", doc("ortizpitch", "INDICTMENT · PARAGRAPHS 39–40", "June 27, 2025: the pitch in the dirt", SI), clips=nx('IND', 2), at=0.55),
 C("Why would a pitcher with a multimillion-dollar contract take that risk? Prosecutor Eric Silverberg told the jury that Clase began asking for kickbacks about two years into the scheme, and cited his finances in April twenty twenty-five. \"He was cash-strapped,\" Silverberg said. The defense did not accept that picture.", *nx('IND', 3)),
 # ---- V THE TRIAL
 G("Chapter five. The trial.", dict(type="chapter", n="V", title="The Trial")),
 C("The trial began in Brooklyn on November fourth. ESPN reported it was the first federal trial of professional players accused of manipulating their own performance since the Black Sox scandal of nineteen twenty-one. It lasted about a month.", *nx('TRI', 4)),
 C("Prosecutors showed jurors text messages, betting records, video of pitches, and bank photos. Witnesses who had bet on the pitches testified. One, according to reporting from the trial, said he won nearly every time he bet on the tips. A DraftKings investigator testified about activity on accounts linked to Clase's home.", *nx('IND', 4)),
 C("The defense said the story was wrong. Clase's lawyer, Michael Ferrara, told the jury that the government's claims were \"ridiculous.\" He said an associate of Clase, Enoc Pena, had cooked up the betting for himself, and he called it \"all Enoc Pena's scheme to take advantage of his relationship to Emmanuel.\"", *nx('IND', 4)),
 C("The defense also said the code words in the texts, like rooster and chicken, were about cockfighting, which is legal in the Dominican Republic. Prosecutors said the words were code for the pitches to bet on. The jury had to choose.", *nx('VERDX', 4)),
 C("For Ortiz, prosecutors pointed to one text. His wife wrote, \"delete the evidence,\" hours after the June twenty-seventh game, according to what was said in court. The government has not alleged that Ortiz deleted his texts. His lawyer, Elizabeth Geddes, said two pitches in the dirt \"are not proof of a conspiracy.\"", *nx('TRI', 4)),
 C("Prosecutor Sean Sherman spent four hours on his summation. He called Clase the heart of the scheme. \"He is the lynchpin,\" Sherman said. And he told the jury that the two pitchers, quote, \"cheated their team, the league and the fans that wanted a fair game.\"", *nx('TRI', 3)),
 C("The defense had a different picture. Ferrara compared Clase to Shohei Ohtani, whose former interpreter was later found to have stolen millions from him. Clase, Ferrara said, was a target, and Pena had built a friendship to use him. It was the story the jury had to weigh against the pitches, the texts, and the money.", *nx('VERDX', 3)),
 # ---- VI THE VERDICT
 G("Chapter six. The verdict.", dict(type="chapter", n="VI", title="The Verdict")),
 C("The jury deliberated for just over two days. On Monday, December seventh, Judge Kiyo Matsumoto read the verdict. Clase: guilty on all four counts. Ortiz: guilty of money laundering conspiracy, not guilty on the other three. And a third man, Robinson Vasquez, was found guilty of wire fraud conspiracy.", *nx('VERD', 5), tone="hype"),
 G("What can Clase face? The statutory maximums in the release are twenty years for each of the two fraud conspiracy counts, five years for the bribery count, and twenty years for money laundering. Added up, sixty-five years. A judge decides the actual sentence, and no sentencing date has been reported.", doc("max", "U.S. ATTORNEY · NOV 9, 2025 · MAXIMUM PENALTIES", "Statutory maximums, not a sentence", SD), clips=nx('VERD', 2), at=0.55),
 C("U.S. Attorney Joseph Nocella said the men \"betrayed our great national pastime.\" Ortiz's lawyer said the jury \"completely rejected the government's allegations that Luis Ortiz ever threw a rigged pitch,\" and that he will fight the money laundering conviction.", *nx('VERD', 4)),
 C("Major League Baseball said it will monitor the sentencing process and continue its efforts to protect the integrity of the game. Both pitchers have been on leave since the summer of twenty twenty-five.", *nx('VERD', 4)),
 C("So here is where it stands. Eighteen pitches, a jury, and a verdict. Clase is convicted on all four counts, Ortiz on one, and a federal judge in Brooklyn will decide what comes next.", *nx('VERDX', 5), tone="hype"),
 G("A pitch is one of the smallest events in sports. Is a sentence of years the right answer when it is rigged for money? Tell us what you think in the comments.", dict(type="end")),
]
# ---- fact-check fixes (factcheck.md, 2026-12-08)
def SS(i, say):
    l = list(lines[i]); l[0] = say; l[3] = None; lines[i] = tuple(l)
def SSR(i, a, b):
    l = list(lines[i]); assert a in l[0], (i, a); l[0] = l[0].replace(a, b); l[3] = None; lines[i] = tuple(l)
def SC(i, **kw):
    l = list(lines[i]); sc = dict(l[2]); sc.update(kw); l[2] = sc; lines[i] = tuple(l)
SS(1, "His teammate, Luis Ortiz, is found guilty on one count, money laundering conspiracy. The jury finds him not guilty on the other three. Prosecutors said Clase threw pitches into the dirt on purpose, so bettors won at least four hundred thousand dollars.")
SSR(2, "The jury has now convicted Clase on every count that charged it.", "The jury convicted Clase on every count. It acquitted Ortiz on three of four.")
SC(3, kicker="SWORN · CASE 030 · VERDICT")
SSR(5, "given to the league's top reliever", "given to the top reliever in each league")
SSR(6, "Then, in July twenty twenty-five, the F-B-I took his phone.", "Then, in July twenty twenty-five, Major League Baseball put him on leave.")
SSR(8, "Both men pleaded not guilty. Both were free", "Both men went to trial. Both were free")
SS(14, "The indictment says that, with Clase's knowledge and approval, bettors placed over a hundred pitch bets and parlays on his pitches, at online sportsbooks.")
SC(15, title="Eight pitches, about seven came in")
SSR(16, "Some of the contact happened during games, which MLB rules forbid. The indictment says that on May", "The indictment says some of the contact happened during games, which MLB rules forbid. It says that on May")
SS(17, "On May nineteenth, twenty twenty-three, in New York against the Mets, the indictment says Clase gave a bettor advance word on one pitch. Bettors wagered it would be faster than ninety-four point nine five, and won about twenty-seven thousand dollars.")
SSR(19, "In April twenty twenty-five, the indictment says, Clase began asking for bribes and kickbacks. The next day, on April thirteenth, it says, he asked a bettor by text whether the bettor had been able to wager anything, and told him to send some of the winnings to the Dominican Republic.", "In April twenty twenty-five, the indictment says, Clase began asking for bribes and kickbacks. On April twelfth, it says, bettors won about fifteen thousand dollars. The next day, Clase asked a bettor by text whether he had been able to wager anything, and told him to send some of it to the Dominican Republic.")
SSR(21, "The sportsbooks were the victims, along with the league and the team.", "Prosecutors named the sportsbooks, the league and the team as the victims.")
SSR(26, "That night, against the St. Louis Cardinals, Ortiz threw a ball in the dirt.", "That day, against the St. Louis Cardinals, the indictment says, Ortiz threw a ball in the dirt.")
SSR(27, "It shows a screenshot of the pitch, which Ortiz threw into the ground far from the strike zone. In all, prosecutors said, the bettors won at least sixty thousand dollars on Ortiz's two pitches.", "It shows a screenshot of the pitch in the ground. In all, prosecutors said, the bettors won at least sixty thousand dollars on Ortiz's two pitches. The jury later acquitted Ortiz on three of the four counts.")
SS(30, "The trial began in Brooklyn on November fourth. Prosecutors argued the pitches were rigged for money. The defense argued they were not. It lasted about a month.")
SSR(31, "activity on accounts linked to Clase's home.", "activity on accounts used at Clase's home, though the data did not show who placed the bets.")
SSR(34, "Elizabeth Geddes", "Liz Geddes")
SSR(36, "whose former interpreter was later found to have stolen millions from him", "whose former interpreter, ESPN reported, stole millions from him")
SSR(41, "Both pitchers have been on leave since the summer of twenty twenty-five.", "Both pitchers have been on leave since July twenty twenty-five, MLB.com reported.")
SS(42, "So here is where it stands. Prosecutors cited at least eighteen pitches. A jury convicted Clase on all four counts and Ortiz on one, and a federal judge in Brooklyn will decide what comes next.")
# derived show: digits for readability
_RE = [(r"\bF-B-I\b", "FBI"), (r"forty-three", "43")]
def _fx(t):
    for a, b in [("F-B-I", "FBI"), ("ninety-four point nine five", "94.95"), ("four hundred thousand dollars", "$400,000"), ("sixty thousand dollars", "$60,000"), ("fifty thousand dollars", "$50,000"), ("thirty-eight thousand dollars", "$38,000"), ("fifty-eight thousand dollars", "$58,000"), ("twenty twenty-five", "2025"), ("twenty twenty-three", "2023"), ("twenty twenty-six", "2026"), ("nineteen twenty-one", "1921"), ("sixty-five years", "65 years")]:
        t = t.replace(a, b)
    return t
lines = [tuple([l[0], l[1], l[2], (l[3] if l[3] else _fx(l[0])), l[4], l[5], l[6]]) for l in lines]
out = []
for say, kind, payload, show, tone, clips, at in lines:
    if kind == 'G' and isinstance(payload, dict) and payload.get('type') == 'chapter':
        kind = 'C'; payload = [VERDX[(len(out) * 7) % len(VERDX)]]
    item = {"say": say, "tone": tone, "pause": 0.5}
    if show: item["show"] = show
    d = len(say.split()) / 2.55
    if kind == "G":
        item["scene"] = payload
        if clips:
            cl = have(clips); seg = max(2.5, d * (1 - at) / len(cl))
            item["cuts"] = [{"at": round(at + (1 - at) * q / len(cl), 3), "scene": clipscene(cl[q], seg)} for q in range(len(cl))]
    else:
        names = have(payload)
        n = max(1, min(len(names), -(-int(d * 10) // 55)))
        names = names[:n]; seg = d / n
        item["scene"] = clipscene(names[0], seg)
        if n > 1:
            item["cuts"] = [{"at": round(q / n, 3), "scene": clipscene(names[q], seg)} for q in range(1, n)]
    out.append(item)
json.dump({"label": "SWORN 030 · EMMANUEL CLASE, PITCHES IN THE DIRT", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
