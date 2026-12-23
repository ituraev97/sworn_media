#!/usr/bin/env python3
"""Episode 037 — Sheng Thao, ex-Oakland mayor: convicted Dec 22, 2026 (N.D. Cal., Judge Gonzalez Rogers).
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = [c for f in "abcd" for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))]
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
GROUPS = ("VERDICT", "TRIAL", "INDICT", "RAID")
SI = "Indictment, U.S. v. Thao et al., N.D. Cal. (filed Jan. 9, 2025)"
SV = "U.S. Attorney's Office, N.D. Cal., release, Dec. 22, 2026"
SJ = "U.S. Attorney's Office, N.D. Cal., release, Jan. 17, 2025"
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
    names = [c["name"] for c in POOLJ if GROUP[c["name"]] == g and ok(c["name"])]
    byw = {}
    for n in names: byw.setdefault(int(n.rsplit("_", 1)[1]), []).append(n)
    out = []
    for w in sorted(byw): out += byw[w]
    return out
POOLS = {k: mkpool(k) for k in GROUPS}
def cap(n):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    return CL[n] - ptr[n] - 0.2
SRCUSE = {}
def nx(k, n):
    # least-used source first (max variety), preferring pool k; never wrap a clip to 0.0
    r = []
    for _ in range(n):
        best = None
        for pk in [k] + [x for x in GROUPS if x != k]:
            for nm in POOLS[pk]:
                if nm in r or cap(nm) < 5.0: continue
                u = SRCUSE.get(nm.rsplit("_", 1)[0], 0) + (0 if pk == k else 0.5) + (4 if ptr.get(nm, 0) > 0 else 0)
                if best is None or u < best[0]: best = (u, nm)
        if best:
            r.append(best[1]); SRCUSE[best[1].rsplit("_", 1)[0]] = SRCUSE.get(best[1].rsplit("_", 1)[0], 0) + 1
    return r
def L(say, kind, payload, show=None, tone="normal", clips=None, at=0.5): return (say, kind, payload, show, tone, clips, at)
C = lambda say, pool, n=6, show=None, tone="normal": L(say, "C", (pool, n), show, tone)
G = lambda say, scene, show=None, tone="normal", clips=None, at=0.5: L(say, "G", scene, show, tone, clips, at)
CH = lambda n, t, pool="SEARCH": L(t, "CH", dict(type="chapter", n=n, title=t), None, "normal", (pool,))
lines = [
 # ---- COLD OPEN
 C("Tuesday, December twenty-second, twenty twenty-six. A federal jury in Oakland, California, returns its verdict in the corruption trial of the city's former mayor.", "VERDICT", 4, show="Tuesday, December 22, 2026. A federal jury in Oakland, California, returns its verdict in the corruption trial of the city's former mayor.", tone="hype"),
 C("Sheng Thao. Guilty. On all six counts.", "VERDICT", 2, tone="hype"),
 C("The Justice Department says the evidence at trial showed that Thao promised official action as mayor in exchange for a seventy-five-thousand-dollar negative mailer campaign, and ninety-five thousand dollars in payments to her partner for a no-show job.", "VERDICT", 5, show="The Justice Department says the evidence at trial showed that Thao promised official action as mayor in exchange for a $75,000 negative mailer campaign, and $95,000 in payments to her partner for a no-show job."),
 G("This is the case file. The indictment. The Justice Department's releases. The trial coverage. Who paid whom, what the messages say, and what the jury decided.", dict(type="title", kicker="SWORN · CASE 037 · THE VERDICT", title="The Mayor and the Verdict", sub="United States v. Thao et al. · Northern District of California"), clips=("TRIAL", 2), at=0.5),
 # ---- I THE VERDICT
 CH("I", "The Verdict", "VERDICT"),
 C("The jury had been deliberating since December third. Courthouse News counted twelve days. The trial before Chief U.S. District Judge Yvonne Gonzalez Rogers had run about two months.", "VERDICT", 5, show="The jury had been deliberating since December 3. Courthouse News counted 12 days. The trial before Chief U.S. District Judge Yvonne Gonzalez Rogers had run about two months."),
 G("Seven women and five men. Any verdict had to be unanimous, KTVU reported. And it was. Guilty, on every count Thao faced.", dict(type="verdict", kicker="UNITED STATES v. THAO · N.D. CAL.", stamp="GUILTY", big="6 of 6 counts", sub="Sheng Thao · verdict Dec. 22, 2026"), clips=("VERDICT", 2), at=0.55, show="Seven women and five men. Any verdict had to be unanimous, KTVU reported. And it was. Guilty, on every count Thao faced.", tone="hype"),
 G("Conspiracy to commit bribery. Bribery involving programs that receive federal funds. Conspiracy to commit honest services mail and wire fraud. Honest services mail fraud. And two counts of honest services wire fraud.", doc("v_c", "U.S. ATTORNEY · DEC. 22, 2026", "THE COUNTS", SV), clips=("VERDICT", 1), at=0.7),
 C("Three others were convicted with her. Andre Jones, her longtime romantic partner. David Duong, who ran a recycling company that served Oakland households. And his son, Andy Duong.", "VERDICT", 4),
 C("KTVU reported that Jones and David Duong were found not guilty of honest services mail fraud, and convicted on the other counts. Andy Duong was convicted on all seven, including making false statements to federal agents.", "VERDICT", 5, show="KTVU reported that Jones and David Duong were found not guilty of honest services mail fraud, and convicted on the other counts. Andy Duong was convicted on all 7, including making false statements to federal agents."),
 G("United States Attorney Craig Missakian said, quote, public service is a public trust. And the hardworking families of the City of Oakland deserve elected officials who put the interests of the people above their own. The former mayor betrayed that trust and, today, a jury held her accountable. End quote.", doc("v_q", "U.S. ATTORNEY CRAIG MISSAKIAN", "THE STATEMENT AFTER THE VERDICT", SV), clips=("VERDICT", 1), at=0.7),
 G("How much prison? The Justice Department lists the maximums. Twenty years for each fraud count, including the fraud conspiracy. Ten years for the bribery count. Five years for the bribery conspiracy. Add up the six counts against Thao and the ceiling is ninety-five years, KTVU reported.", doc("v_p", "U.S. ATTORNEY · DEC. 22, 2026", "MAXIMUM PENALTIES", SV), clips=("VERDICT", 1), at=0.75, show="How much prison? The Justice Department lists the maximums. 20 years for each fraud count, including the fraud conspiracy. 10 years for the bribery count. 5 years for the bribery conspiracy. Add up the six counts against Thao and the ceiling is 95 years, KTVU reported."),
 C("That is a ceiling, not a prediction. The judge sets the sentence after considering the federal sentencing guidelines. No sentencing date has been announced. KTVU reported that a post-trial motion is expected in January, when a sentencing date will likely be announced.", "VERDICT", 5),
 C("KTVU reported the defendants were allowed to go home. Thao's attorney, Jeffrey Tsai, said the defense was disappointed and would evaluate its options, CBS reported. Thao had no statement at that time.", "VERDICT", 4, tone="hype"),
 C("The investigation was run by the FBI, the Postal Inspection Service, and IRS Criminal Investigation. IRS Criminal Investigation's John Abram said, quote, public corruption schemes may be built on promises and influence, but following the money often tells the clearest and most accurate story.", "VERDICT", 5),
 # ---- II THE MAYOR AND THE RAID
 CH("II", "The Mayor and the Raid", "RAID"),
 C("Thao served on the Oakland City Council from twenty nineteen. She was elected mayor in November twenty twenty-two, and took office on January ninth, twenty twenty-three, the indictment says.", "RAID", 4, show="Thao served on the Oakland City Council from 2019. She was elected mayor in November 2022, and took office on January 9, 2023, the indictment says."),
 C("Then, on June twentieth, twenty twenty-four, federal agents raided her home and other locations around the Bay Area, ABC7 reported. She said she had done nothing wrong.", "RAID", 5, tone="hype", show="Then, on June 20, 2024, federal agents raided her home and other locations around the Bay Area, ABC7 reported. She said she had done nothing wrong."),
 C("Voters recalled her that November. She left office. And on January seventeenth, twenty twenty-five, federal prosecutors unsealed an indictment.", "RAID", 4, show="Voters recalled her that November. She left office. And on January 17, 2025, federal prosecutors unsealed an indictment."),
 G("Eight counts, against four people. Sheng Thao. Andre Jones. David Duong. Andy Duong. The release carried the standard warning. An indictment merely alleges that crimes have been committed. All defendants are presumed innocent until proven guilty beyond a reasonable doubt.", doc("i_b", "U.S. ATTORNEY · JAN. 17, 2025", "THE INDICTMENT IS UNSEALED", SJ), clips=("INDICT", 2), at=0.6),
 C("Thao pleaded not guilty. So did the others. What follows is what prosecutors alleged in that indictment, and what the Justice Department says the evidence at trial established.", "INDICT", 4),
 # ---- III THE DEAL
 CH("III", "The Deal", "INDICT"),
 G("The indictment opens with an overview of the arrangement. Thao, it says, promised to take official actions as mayor. To buy housing units from the Duongs' housing company. To extend the contract for their recycling company. And to appoint senior city officials they selected.", doc("ind_over", "INDICTMENT · U.S. v. THAO ET AL.", "PARAGRAPH 1 · THE ARRANGEMENT", SI), clips=("INDICT", 1), at=0.7),
 C("In exchange, the indictment says, the Duongs and a local businessman promised seventy-five thousand dollars for negative mailers aimed at her opponents. And three hundred thousand dollars, for a no-show job for Thao's partner, Andre Jones.", "INDICT", 4, show="In exchange, the indictment says, the Duongs and a local businessman promised $75,000 for negative mailers aimed at her opponents. And $300,000, for a no-show job for Thao's partner, Andre Jones."),
 G("It starts with a text. On October seventh, twenty twenty-two, one month before the election, the indictment says a businessman it calls Co-Conspirator One met with Thao. Then he messaged Andy Duong. Quote, she will buy one hundred units. If mayor. Quote, thirty million dollar contract for one hundred units.", doc("ind_text", "INDICTMENT · PARAGRAPH 17", "THE TEXT MESSAGES · AFTER THE OCT. 7, 2022 MEETING", SI), clips=("INDICT", 1), at=0.7, tone="hype", show="It starts with a text. On October 7, 2022, one month before the election, the indictment says a businessman it calls Co-Conspirator 1 met with Thao. Then he messaged Andy Duong. Quote, She will buy 100 units. If mayor. Quote, $30 million contract for 100 units."),
 C("Four days later, the indictment says, Thao, Andy Duong and that businessman met at a fundraiser. On October seventeenth, a seventy-five-thousand-dollar check from the recycling company was deposited into the businessman's account, to pay for the mailers.", "INDICT", 5, show="Four days later, the indictment says, Thao, Andy Duong and that businessman met at a fundraiser. On October 17, a $75,000 check from the recycling company was deposited into the businessman's account, to pay for the mailers."),
 C("The indictment says the mailers went out to Oakland voters on November first. The election was held on November eighth. Thao was declared the winner on or about November twenty-first.", "INDICT", 4, show="The indictment says the mailers went out to Oakland voters on November 1. The election was held on November 8. Thao was declared the winner on or about November 21."),
 G("Ten days after the election, the indictment says, the businessman texted Andy Duong. Quote, so we may go to jail. But we are one hundred million dollars richer. Andy Duong replied, quote, money buys everything.", doc("ind_jail", "INDICTMENT · PARAGRAPH 25", "A TEXT AFTER THE ELECTION · NOV. 18, 2022", SI), clips=("INDICT", 1), at=0.75, tone="hype", show="Ten days after the election, the indictment says, the businessman texted Andy Duong. Quote, So we may go to jail... But we are $100 million dollars richer. Andy Duong replied, quote, Money buys everything."),
 C("On December seventh, the indictment says, Thao, Jones, Andy Duong and the businessman met at a restaurant in San Leandro. Thao and Jones asked that payments to Jones begin. Within days, checks started going to Jones.", "INDICT", 5, show="On December 7, the indictment says, Thao, Jones, Andy Duong and the businessman met at a restaurant in San Leandro. Thao and Jones asked that payments to Jones begin. Within days, checks started going to Jones."),
 C("A week later, on December fourteenth, the businessman messaged Andy Duong, the indictment says. Quote, I gave the twenty k to Andre Jones as a loan. FYI.", "INDICT", 3, show="A week later, on December 14, the businessman messaged Andy Duong, the indictment says. Quote, I gave the $20 k to Andre Jones as a loan\u2014 FYI."),
 C("Between December twenty twenty-two and November twenty twenty-three, Jones received a total of ninety-five thousand dollars, the indictment says. Two of the checks, for thirty-five thousand dollars each, came from the housing company.", "INDICT", 4, show="Between December 2022 and November 2023, Jones received a total of $95,000, the indictment says. Two of the checks, for $35,000 each, came from the housing company."),
 G("On March ninth, twenty twenty-three, the indictment says, Thao, Jones, both Duongs and the businessman had dinner in Berkeley. The deal was updated. Jones could receive up to three million dollars, instead of three hundred thousand, if Oakland bought three hundred housing units.", doc("ind_deal", "INDICTMENT · PARAGRAPH 30", "THE DINNER · MARCH 9, 2023", SI), clips=("INDICT", 1), at=0.7, show="On March 9, 2023, the indictment says, Thao, Jones, both Duongs and the businessman had dinner in Berkeley. The deal was updated. Jones could receive up to $3 million, instead of $300,000, if Oakland bought 300 housing units."),
 G("Weeks later, the businessman sent Andy Duong a summary titled, quote, Deal Points for Sheng Thao. It listed mailers for sixty-eight thousand households. A ten-year extension for the recycling company. And appointments to city departments. Andy Duong confirmed it, the indictment says.", doc("ind_pts", "INDICTMENT · PARAGRAPH 31", "THE \"DEAL POINTS\" · MARCH 26, 2023", SI), clips=("INDICT", 1), at=0.75, show="Weeks later, the businessman sent Andy Duong a summary titled, quote, Deal Points for Sheng Thao. It listed mailers for 68,000 households. A 10-year extension for the recycling company. And appointments to city departments. Andy Duong confirmed it, the indictment says."),
 G("And on November twenty-eighth, twenty twenty-three, at a housing company board meeting that was recorded, the indictment says David Duong said, quote, the deal is the deal.", doc("ind_dealis", "INDICTMENT · PARAGRAPH 49", "A RECORDED BOARD MEETING · NOV. 28, 2023", SI), clips=("INDICT", 1), at=0.7, tone="hype", show="And on November 28, 2023, at a housing company board meeting that was recorded, the indictment says David Duong said, quote, the deal is the deal."),
 # ---- IV THE APPOINTMENT AND THE RENT
 CH("IV", "The Appointment and the Rent", "RAID"),
 C("What did the mayor do in office? The indictment says she took steps. At the March ninth dinner, it says, Thao discussed making a person the Duongs and the businessman favored the director of the city's housing department.", "RAID", 4, show="What did the mayor do in office? The indictment says she took steps. At the March 9 dinner, it says, Thao discussed making a person the Duongs and the businessman favored the director of the city's housing department."),
 C("The next day, March tenth, the indictment says, the interim city administrator appointed that person interim deputy director. The administrator did not think the person's experience qualified for a director-level job. But based on Thao's influence and direction, the indictment says, the administrator made the appointment.", "RAID", 5, show="The next day, March 10, the indictment says, the interim city administrator appointed that person interim deputy director. The administrator did not think the person's experience qualified for a director-level job. But based on Thao's influence and direction, the indictment says, the administrator made the appointment."),
 C("In January twenty twenty-four, the indictment says, Thao told the city administrator to set up a visit to the housing company. He toured it on January seventh, with David Duong and the businessman present.", "RAID", 4, show="In January 2024, the indictment says, Thao told the city administrator to set up a visit to the housing company. He toured it on January 7, with David Duong and the businessman present."),
 G("Then there is the rent. Financial records indicate, the indictment says, that from about December twenty twenty-one, Thao paid the rent on the home she shared with Jones. Later, they both contributed. Starting in January twenty twenty-three, soon after the payments to Jones began, Jones paid all of it.", doc("ind_rent", "INDICTMENT · PARAGRAPHS 54–55", "THE MONEY TRAIL · RENT AND BILLS", SI), clips=("RAID", 1), at=0.7, show="Then there is the rent. Financial records indicate, the indictment says, that from about December 2021, Thao paid the rent on the home she shared with Jones. Later, they both contributed. Starting in January 2023, soon after the payments to Jones began, Jones paid all of it."),
 C("There was also a trip. In late July and early August twenty twenty-three, the indictment says, Thao, Jones, both Duongs and other Bay Area officials joined a trade delegation to Vietnam, hosted by a business association closely tied to the Duongs. The Port of Oakland reimbursed the association for part of the cost of Thao's trip. Sponsors paid for Jones, too.", "INDICT", 5, show="There was also a trip. In late July and early August 2023, the indictment says, Thao, Jones, both Duongs and other Bay Area officials joined a trade delegation to Vietnam, hosted by a business association closely tied to the Duongs. The Port of Oakland reimbursed the association for part of the cost of Thao's trip. Sponsors paid for Jones, too."),
 C("On May fourteenth, twenty twenty-four, David Duong signed a letter asking the city for a ten-year extension of the recycling contract, the indictment says. Five weeks later, agents raided.", "INDICT", 4, show="On May 14, 2024, David Duong signed a letter asking the city for a 10-year extension of the recycling contract, the indictment says. Five weeks later, agents raided."),
 C("The indictment says the defendants hid the scheme. Payments went to Jones, at Thao's direction, to avoid a paper trail to her. Jones was presented as having a real job. Invoices were false. And benefits were left off California disclosure forms.", "INDICT", 5),
G("The last count was Andy Duong's alone. The indictment says that on June twentieth, twenty twenty-four, the day of the raids, agents interviewed him for about three hours. Three times, it says, they asked whether he knew of payments to Jones from the housing company or people tied to it. Each time, it says, he answered that he knew of none. The jury convicted him of making false statements.", doc("ind_lie", "INDICTMENT · PARAGRAPHS 56–57", "FALSE STATEMENTS TO THE FBI · JUNE 20, 2024", SI), clips=("RAID", 1), at=0.7, show="The last count was Andy Duong's alone. The indictment says that on June 20, 2024, the day of the raids, agents interviewed him for about three hours. Three times, it says, they asked whether he knew of payments to Jones from the housing company or people tied to it. Each time, it says, he answered that he knew of none. The jury convicted him of making false statements."),
 # ---- V THE TRIAL
 CH("V", "The Trial", "TRIAL"),
 C("The trial opened in mid-October. Its central witness was Mario Juarez, a former business partner of David Duong, CBS reported. Juarez had already pleaded guilty to conspiracy to commit bribery, and agreed to cooperate.", "TRIAL", 5),
 C("Prosecutors told jurors they did not have to rely on him alone. Assistant U.S. Attorney Abraham Fine pointed to text messages, secret audio recordings, photographs, and electronic notes, KTVU reported.", "TRIAL", 5),
C("Fine told the jury, quote, no doubt Mario Juarez is a criminal. He pled guilty to engaging in a bribery conspiracy with these defendants, but Mario Juarez is not on trial here. End quote. KTVU reported.", "TRIAL", 4, tone="hype"),
 C("In rebuttal on December third, Courthouse News reported, Fine said, quote, it doesn't make sense to bribe a public official without having the public official onboard.", "TRIAL", 4, show="In rebuttal on December 3, Courthouse News reported, Fine said, quote, It doesn't make sense to bribe a public official without having the public official onboard."),
C("The defense went after Juarez. KTVU reported the defense said he was a liar who invented a corruption story to get revenge on enemies. Thao's lawyer, Jeffrey Tsai, called Juarez's story, quote, pure fiction.", "TRIAL", 5),
 C("Tsai described Thao as a hard worker who had survived homelessness and domestic violence, and rose to lead Oakland through crises, KTVU reported.", "TRIAL", 4),
 C("Before the jury deliberated, the defense moved to dismiss the case over alleged prosecutorial misconduct. It argued prosecutors let Juarez lie on the stand without correcting him. Prosecutors answered that the lies were not material, and that the evidence was overwhelming anyway, CBS reported.", "TRIAL", 5),
C("In closing arguments, KTVU reported, Tsai told jurors Thao had committed no crimes.", "TRIAL", 3),
C("Fine argued that David Duong was, quote, the director, of the scheme, ABC7 reported. Then the jury went out. Courthouse News counted twelve days of deliberation before the verdict.", "TRIAL", 4, tone="hype", show="Fine argued that David Duong was \"the director\" of the scheme, ABC7 reported. Then the jury went out. Courthouse News counted 12 days of deliberation before the verdict."),
 # ---- VI WHAT COMES NEXT
 CH("VI", "What Comes Next", "VERDICT"),
C("Sentencing has not been scheduled. A post-trial motion is expected in January, KTVU reported. And Thao's lawyer says the defense is weighing its options, which in federal court can include an appeal.", "VERDICT", 5),
C("Attorneys for David Duong said they were very frustrated and believe it is a wrongful conviction, CBS reported.", "VERDICT", 4),
 C("The FBI's special agent in charge, Scott Schelble, called it, quote, a scheme in which public power was traded for private benefit.", "VERDICT", 4),
C("Oakland's current mayor, Barbara Lee, said no one is above the law, CBS reported.", "VERDICT", 3),
C("So, the numbers. Six counts, six guilty verdicts. Seventy-five thousand dollars in mailers. Ninety-five thousand dollars in payments to Jones. Twelve days of deliberation, by Courthouse News's count. And a ceiling of ninety-five years that no one can yet say will matter.", "VERDICT", 5, tone="hype", show="So, the numbers. 6 counts, 6 guilty verdicts. $75,000 in mailers. $95,000 in payments to Jones. 12 days of deliberation, by Courthouse News's count. And a ceiling of 95 years that no one can yet say will matter."),
G("A jury has convicted Oakland's former mayor of bribery and fraud offenses. What her sentence will be is not in the record yet. Was this verdict the right call? Tell us in the comments.", dict(type="end"), clips=("VERDICT", 2), at=0.2),
]
def _fx(t):
    for a, b in [("N-H-P-R", "NHPR"), ("A-D-P", "ADP"), ("F-B-I", "FBI"), ("I-D", "ID"), ("L-L-C N-U-F", "LLC NUF"), ("twenty twenty-six", "2026"), ("twenty twenty-five", "2025"), ("twenty twenty-four", "2024"), ("twenty twenty-three", "2023"), ("twenty twenty-two", "2022"), ("twenty twenty-seven", "2027"), ("twenty twenty-one", "2021"), ("twenty twenty", "2020"), ("twenty nineteen", "2019"), ("twenty sixteen", "2016"), ("one hundred seventy-five dollars", "$175"), ("thirty-one thousand, one hundred dollars", "$31,100"), ("two hundred thousand dollars", "$200,000"), ("thirty-one-year-old", "31-year-old"), ("eight thirty-four", "8:34"), ("eighteen hundred feet", "1,800 feet"), ("seventy miles", "70 miles"), ("thirty miles", "30 miles"), ("Thirty-four minutes", "34 minutes"), ("twelve months and one day", "12 months and one day"), ("twelve months and a day", "12 months and a day"), ("November four zero eight one two", "N40812"), ("nineteen seventy-three", "1973"), ("forty-one-minute", "41-minute"), ("thirty-one employees", "31 employees"), ("up to twenty years", "up to 20 years"), ("fourteen days", "14 days")]:
        t = t.replace(a, b)
    return t
lines = [tuple([l[0], l[1], l[2], (l[3] if l[3] else _fx(l[0])), l[4], l[5], l[6]]) for l in lines]
out = []
for say, kind, payload, show, tone, clips, at in lines:
    item = {"say": say, "tone": tone, "pause": 0.5}
    if show and show != say: item["show"] = show
    d = len(say.split()) / 2.55
    if kind == "CH":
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
json.dump({"label": "SWORN 037 · SHENG THAO, THE MAYOR AND THE VERDICT", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
