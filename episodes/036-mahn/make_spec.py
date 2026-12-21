#!/usr/bin/env python3
"""Episode 036 — Andrew Mahn: convicted hacker (D.N.H. 23-cr-17 / N.D. Ill. 21-cr-177), plane left Laconia NH Dec 13, 2026, found empty in Quebec Dec 17; says he is in Moscow.
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = [c for f in "abcd" for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))]
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
GROUPS = ("SEARCH", "FOUND", "RUSSIA", "CASE")
SP = "U.S. Attorney's Office, D.N.H., plea agreement, Nov. 2023"
SC = "FBI affidavit, N.D. Ill. complaint, Mar. 17, 2021"
SJ = "U.S. Attorney's Office, D.N.H., release, Nov. 28, 2023"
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
                u = SRCUSE.get(nm.rsplit("_", 1)[0], 0) + (0 if pk == k else 0.5)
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
 C("Sunday, December thirteenth, twenty twenty-six. A rented single-engine Piper takes off from Laconia Municipal Airport in New Hampshire, at about eight thirty-four in the morning.", "SEARCH", 5, tone="hype"),
 C("Thirty-four minutes later, its last transponder signal puts it over Berlin, New Hampshire, at about eighteen hundred feet. Then the signal stops.", "SEARCH", 4),
 C("Four days later, the plane turns up at an airport near Montreal, Quebec provincial police say. There is no one in it, and no one near it.", "FOUND", 4, tone="hype"),
 C("The man believed to have been at the controls is thirty-one-year-old Andrew Mahn. A convicted federal felon, still on supervised release.", "FOUND", 4),
 C("And now WIRED reports that Mahn, on a video call, says he is in Moscow. Officials have not confirmed that.", "RUSSIA", 4, tone="hype"),
 G("This is the case file. A hack. A fake passport. A sentence. A judge's mistake. And a plane. From court records, the Justice Department, and the reporting. Everything about where he is now is unconfirmed.", dict(type="title", kicker="SWORN · CASE 036 · CONVICTED, THEN MISSING", title="The Hacker and the Plane", sub="United States v. Mahn · District of New Hampshire"), clips=("FOUND", 2), at=0.55),
 # ---- I THE FLIGHT
 CH("I", "The Flight", "SEARCH"),
 C("The plane was owned by Emerson Aviation, a Gilford, New Hampshire company that rented it. AVweb lists it as a nineteen seventy-three Piper PA-28, tail number November four zero eight one two. Mahn, according to the FAA database, had held a private pilot license since twenty nineteen.", "SEARCH", 5, show="The plane was owned by Emerson Aviation, a Gilford, New Hampshire company that rented it. AVweb lists it as a 1973 Piper PA-28, tail number N40812. Mahn, according to the FAA database, had held a private pilot license since 2019."),
 C("The flight was supposed to end at Berlin Regional Airport, about seventy miles north. It never did. Police were alerted Monday when Mahn failed to return the plane, Newsweek reported.", "SEARCH", 4),
 C("On Monday, the FAA first listed the plane as crashed. Then it said that was an error. The aircraft, it said, had not been located.", "SEARCH", 4),
 C("Searchers went out anyway. New Hampshire State Police, Fish and Game, the Army National Guard, the Civil Air Patrol, and drone teams, local outlets reported, combing the woods of northern New Hampshire.", "SEARCH", 5),
 C("Then, Tuesday night, investigators learned new information, NHPR reported.", "SEARCH", 3, tone="hype"),
 C("On Wednesday, state police said, quote, an investigation has determined that the pilot believed to be at the controls is no longer in the United States.", "SEARCH", 4),
 C("U.S. Attorney Erin Creegan said federal authorities were investigating Mahn's, quote, involvement with an aircraft, that left Laconia. The Justice Department added that the whereabouts of the aircraft were, quote, currently unknown.", "SEARCH", 5),
 G("Thursday, December seventeenth, a little before one in the afternoon. The Piper turns up at Saint-Hyacinthe airport, about thirty miles from Montreal, Quebec provincial police said. No one is on or near it.", dict(type="timeline", kicker="THE PLANE · DEC 13–17, 2026", events=[{"date": "SUN DEC 13", "text": "Takes off from Laconia, N.H."}, {"date": "TUE DEC 15", "text": "Search; FAA 'crashed' notice withdrawn"}, {"date": "THU DEC 17", "text": "Found empty in Saint-Hyacinthe, Quebec"}], at=2, src="NHPR, Newsweek, CTV News, Boston.com · Dec. 2026"), clips=("FOUND", 3), at=0.45),
 C("Quebec police said, quote, all indications suggest that the presumed pilot may have left Canada. The Royal Canadian Mounted Police said they believed the person being sought may have left as well.", "FOUND", 5),
 C("The company that rented the Piper to Mahn told Global News, quote, we certainly rented it to him with the understanding that it would be returned.", "FOUND", 4, tone="hype"),
 C("How did he get from a Quebec airfield to anywhere else? Authorities have not said. Court documents suggest he may have used fraudulent identification, Global News reported, but it said there is no confirmation of that.", "FOUND", 5),
 # ---- II THE HACK
 CH("II", "The Hack", "CASE"),
 C("To understand how a man like this ends up on a flight like that, go back to twenty twenty. Andrew Mahn had once worked as a radio technician for a communications company in Chicago. Court papers call it Company A. News reports name it as Motorola Solutions.", "CASE", 5, show="To understand how a man like this ends up on a flight like that, go back to 2020. Andrew Mahn had once worked as a radio technician for a communications company in Chicago. Court papers call it Company A. News reports name it as Motorola Solutions."),
 C("He later worked for the Massachusetts Port Authority, called Massport. While he worked there, the plea agreement says, he went after his former employer.", "CASE", 4),
 G("In August and September twenty twenty, he sent spear-phishing emails to company employees. Each carried a link to a fake login page that looked like the company's payroll page. Several employees typed in their passwords.", doc("plea_hack", "PLEA AGREEMENT · U.S. v. MAHN, D.N.H.", "THE OFFENSE CONDUCT · STIPULATED FACTS", SP), clips=("CASE", 1), at=0.65, show="In August and September 2020, he sent spear-phishing emails to company employees. Each carried a link to a fake login page that looked like the company's payroll page. Several employees typed in their passwords."),
 G("The F-B-I's affidavit quotes one of the emails. Quote, there is a task awaiting your approval in A-D-P Payroll, e-Time. Subject line, approvals pending. The affidavit says the emails went to thirty-one employees, in four waves.", doc("cmp_email", "FBI AFFIDAVIT · U.S. v. MAHN, N.D. ILL.", "A SPEAR-PHISHING EMAIL · AUG. 7, 2020", SC), clips=("CASE", 1), at=0.65, show="The FBI's affidavit quotes one of the emails. Quote, There is a task awaiting your approval in ADP Payroll (eTime). Subject line, Approvals Pending. The affidavit says the emails went to 31 employees, in four waves."),
 C("But passwords were not enough. The company used multi-factor authentication, a second code sent to a phone. So, the plea agreement says, Mahn sent text messages over several weeks, telling one employee he had to, quote, confirm, his phone was linked to his account.", "CASE", 5),
 C("On September twenty-eighth, twenty twenty, that employee texted back his code. Mahn then changed the employee's settings so future codes would go to Mahn's own phones.", "CASE", 4, tone="hype", show="On September 28, 2020, that employee texted back his code. Mahn then changed the employee's settings so future codes would go to Mahn's own phones."),
 G("Inside, the plea agreement says, he reached servers holding software code capable of unlocking features on an unlimited number of the company's radios. Features that normally cost up to one hundred seventy-five dollars per radio.", doc("plea_feat", "PLEA AGREEMENT · U.S. v. MAHN, D.N.H.", "THE VALUE OF THE FEATURES", SP), clips=("CASE", 1), at=0.65, show="Inside, the plea agreement says, he reached servers holding software code capable of unlocking features on an unlimited number of the company's radios. Features that normally cost up to $175 per radio."),
 C("Prosecutors later said the investigation cost the company about two hundred thousand dollars, the Boston Globe reported. The Globe also reported that records show Mahn maintains the hack was only an, quote, intellectual exercise.", "CASE", 4, show="Prosecutors later said the investigation cost the company about $200,000, the Boston Globe reported. The Globe also reported that records show Mahn maintains the hack was only an, quote, intellectual exercise."),
 C("What does the plea agreement list as evidence? The fake login page was paid for in bitcoin. His personal email opened the crypto wallet that paid. And his Massport work account visited the company's website from the same internet address, at least thirteen times, from the same internet address that sent the phishing texts.", "CASE", 5, show="What does the plea agreement list as evidence? The fake login page was paid for in bitcoin. His personal email opened the crypto wallet that paid. And his Massport work account visited the company's website from the same internet address, at least 13 times, from the same internet address that sent the phishing texts."),
 G("A sealed criminal complaint, sworn by an F-B-I agent, was filed in Chicago on March seventeenth, twenty twenty-one. Eleven days later, on March twenty-eighth, agents searched his home and phone. They recovered several of the company's radios, including the one whose serial number matched the radio that had been unlocked.", doc("cmp_sum", "FBI AFFIDAVIT · U.S. v. MAHN, N.D. ILL.", "THE COMPLAINT · MAR. 17, 2021 · ALLEGATIONS", SC), clips=("CASE", 1), at=0.65, show="A sealed criminal complaint, sworn by an FBI agent, was filed in Chicago on March 17, 2021. Eleven days later, on March 28, agents searched his home and phone. They recovered several of the company's radios, including the one whose serial number matched the radio that had been unlocked."),
 C("A grand jury in the Northern District of Illinois indicted him that October. Mahn was released on conditions while the case went forward.", "CASE", 3),
 # ---- III THE PASSPORT
 CH("III", "The Passport", "CASE"),
 G("While he was out on those conditions, the plea agreement says, on November fifteenth, twenty twenty-two, he went to the Kimball Library in Atkinson, New Hampshire, and applied for a United States passport. In a false name.", doc("plea_pass", "PLEA AGREEMENT · U.S. v. MAHN, D.N.H.", "THE PASSPORT APPLICATION · NOV. 15, 2022", SP), clips=("CASE", 1), at=0.6, show="While he was out on those conditions, the plea agreement says, on November 15, 2022, he went to the Kimball Library in Atkinson, New Hampshire, and applied for a United States passport. In a false name."),
 C("He gave a false date of birth. He used his own photograph. He supported the application with a student I-D card from a fictional school, and a New Hampshire I-D card, and a falsely generated New Hampshire birth certificate.", "CASE", 5, show="He gave a false date of birth. He used his own photograph. He supported the application with a student ID card from a fictional school, and a New Hampshire ID card, and a falsely generated New Hampshire birth certificate."),
 C("Fingerprint analysis found three of his fingerprints on the birth certificate. A fourth was on a form claiming he had never been issued a Social Security number.", "CASE", 4, tone="hype"),
 G("Then, on December fifteenth, twenty twenty-two, he wrote to the office of U.S. Senator Maggie Hassan, asking for help speeding up the passport. Quote, I have just found out I need to book international travel shortly for family reasons in the coming weeks to Germany.", doc("plea_letter", "PLEA AGREEMENT · U.S. v. MAHN, D.N.H.", "THE LETTER TO A SENATOR'S OFFICE · DEC. 15, 2022", SP), clips=("CASE", 1), at=0.65, show="Then, on December 15, 2022, he wrote to the office of U.S. Senator Maggie Hassan, asking for help speeding up the passport. Quote, I have just found out I need to book international travel shortly for family reasons in the coming weeks to Germany."),
 G("He was indicted in New Hampshire on February fifteenth, twenty twenty-three, for a false statement in a passport application, false statements, and aggravated identity theft. He was arrested on May second. The Justice Department said these were allegations at the time.", doc("ar_b", "U.S. ATTORNEY · MAY 3, 2023", "INDICTED FOR PASSPORT FRAUD · ALLEGATIONS", "U.S. Attorney's Office, D.N.H., release, May 3, 2023"), clips=("CASE", 1), at=0.6, show="He was indicted in New Hampshire on February 15, 2023, for a false statement in a passport application, false statements, and aggravated identity theft. He was arrested on May 2. The Justice Department said these were allegations at the time."),
 # ---- IV THE PLEA AND THE SENTENCE
 CH("IV", "The Plea and the Sentence", "CASE"),
 G("In November twenty twenty-three, Mahn pleaded guilty to two counts. Wire fraud, for the hack. And making a false statement in a passport application. Judge Landya McCafferty was assigned the case.", doc("pl_b", "U.S. ATTORNEY · NOV. 28, 2023", "PLEADS GUILTY · PASSPORT FRAUD AND WIRE FRAUD", SJ), clips=("CASE", 1), at=0.6, show="In November 2023, Mahn pleaded guilty to two counts. Wire fraud, for the hack. And making a false statement in a passport application. Judge Landya McCafferty was assigned the case."),
 C("Wire fraud carries up to twenty years. Passport fraud, up to ten. The government agreed to dismiss the earlier indictments, in New Hampshire and in Chicago, after sentencing.", "CASE", 4, show="Wire fraud carries up to 20 years. Passport fraud, up to 10. The government agreed to dismiss the earlier indictments, in New Hampshire and in Chicago, after sentencing."),
 G("The deal stipulated a sentence. A total of twelve months and one day.", doc("plea_sent", "PLEA AGREEMENT · U.S. v. MAHN, D.N.H.", "SECTION 6 · THE STIPULATED SENTENCE", SP), clips=("SEARCH", 1), at=0.6, show="The deal stipulated a sentence. A total of 12 months and one day."),
 C("Before sentencing, Fox News reported, prosecutors wrote in a memo, quote, the fact that he was brazen enough to commit passport fraud while on bail showed contempt for the Court.", "CASE", 4),
 G("The sentence: twelve months and a day in prison. Three years of supervised release. Thirty-one thousand, one hundred dollars in restitution.", dict(type="verdict", kicker="UNITED STATES v. MAHN · D.N.H.", stamp="SENTENCED · WIRE FRAUD + PASSPORT FRAUD", big="12 months + 1 day", sub="3 years supervised release · $31,100 restitution", neutral=True), clips=("CASE", 2), at=0.5, show="The sentence: 12 months and a day in prison. Three years of supervised release. $31,100 in restitution."),
 C("He was released in March twenty twenty-four. Fox News reported he paid off the restitution about five months later.", "SEARCH", 3, show="He was released in March 2024. Fox News reported he paid off the restitution about five months later."),
 C("A July twenty twenty-four amended judgment added a condition. He needed court or probation permission before leaving his authorized district.", "SEARCH", 4, show="A July 2024 amended judgment added a condition. He needed court or probation permission before leaving his authorized district."),
 # ---- V THE MISTAKE
 CH("V", "The Mistake", "SEARCH"),
 C("Fast forward to March twenty twenty-six. Mahn was in the third year of his three years of supervision. On March eighteenth, his lawyer, Eric Wolpin, asked the court to end it early.", "SEARCH", 4, show="Fast forward to March 2026. Mahn was in the third year of his three years of supervision. On March 18, his lawyer, Eric Wolpin, asked the court to end it early."),
 C("The filing, Fox News reported, described him as a low risk to reoffend. Prosecutors and the probation office objected. Wolpin wrote that Mahn, quote, turns down work that requires frequent, and sometimes short-notice, travel over state lines.", "SEARCH", 5),
 C("Then came March twenty-third. Judge McCafferty granted the request. The government's fourteen days to respond had not run out.", "SEARCH", 4, tone="hype", show="Then came March 23. Judge McCafferty granted the request. The government's 14 days to respond had not run out."),
 C("Prosecutor Alexander Chen filed an emergency motion to reconsider, calling it a, quote, procedural error, Fox News reported. The next day, the judge vacated her order. Her docket entry, as Fox reported it, said, quote, this was a mistake on my part.", "SEARCH", 5),
 C("On March thirty-first, after a forty-one-minute hearing, Fox reported, she denied the request. His restrictions stayed in place. The Boston Globe reported prosecutors had cited his, quote, willingness to violate court-imposed conditions.", "SEARCH", 5, show="On March 31, after a 41-minute hearing, Fox reported, she denied the request. His restrictions stayed in place. The Boston Globe reported prosecutors had cited his, quote, willingness to violate court-imposed conditions."),
 C("On December first, according to WIRED, Mahn was summoned to appear before a federal grand jury, in a new investigation into computer fraud and aggravated identity theft. WCVB traced that claim to Dougan, and said it could not be independently verified. Such proceedings are normally secret.", "RUSSIA", 5, show="On December 1, according to WIRED, Mahn was summoned to appear before a federal grand jury, in a new investigation into computer fraud and aggravated identity theft. WCVB traced that claim to Dougan, and said it could not be independently verified. Such proceedings are normally secret."),
 # ---- VI MOSCOW?
 CH("VI", "Moscow?", "RUSSIA"),
 C("On Thursday, December seventeenth, WIRED published a report. In a video call, Mahn told its reporter he was in Moscow. He apologized for taking the plane and offered to pay for it. Quote, send me a bill.", "RUSSIA", 5, tone="hype", show="On Thursday, December 17, WIRED published a report. In a video call, Mahn told its reporter he was in Moscow. He apologized for taking the plane and offered to pay for it. Quote, Send me a bill."),
 C("The Russia report traced back to another man, WMUR reported. John Mark Dougan, a former Florida sheriff's deputy who fled to Moscow in twenty sixteen while facing criminal charges, as WIRED and Newsweek reported.", "RUSSIA", 5, show="The Russia report traced back to another man, WMUR reported. John Mark Dougan, a former Florida sheriff's deputy who fled to Moscow in 2016 while facing criminal charges, as WIRED and Newsweek reported."),
 C("Newsweek reported the European Union sanctioned Dougan in December twenty twenty-five over Russian disinformation operations. Dougan told WIRED that Mahn's, quote, intention was only to flee from prosecution.", "RUSSIA", 5, show="Newsweek reported the European Union sanctioned Dougan in December 2025 over Russian disinformation operations. Dougan told WIRED that Mahn's, quote, intention was only to flee from prosecution."),
 C("Dougan gave Global News a photo that purportedly shows the two of them together in Russia. Global News said it had not verified it. U.S. officials have not said where Mahn is.", "RUSSIA", 4),
 C("One more detail, not shown to be connected. Newsweek reported that on November tenth, twenty twenty-six, a company named Test Pilot L-L-C N-U-F was registered in Norway, with Mahn as the contact person. Its stated activity: software for aviation education. The Norwegian register said a registration does not by itself show business operations.", "RUSSIA", 5, show="One more detail, not shown to be connected. Newsweek reported that on November 10, 2026, a company named Test Pilot LLC NUF was registered in Norway, with Mahn as the contact person. Its stated activity: software for aviation education. The Norwegian register said a registration does not by itself show business operations."),
 C("As of December twenty-first, no new criminal charge over the plane has been reported. The U.S. Attorney's Office in New Hampshire told WCVB it could not comment on the case.", "RUSSIA", 4),
 C("And on paper, Mahn is still under federal supervision, which would ordinarily run into March twenty twenty-seven, AVweb reported.", "RUSSIA", 4, show="And on paper, Mahn is still under federal supervision, which would ordinarily run into March 2027, AVweb reported."),
 C("So the numbers. Thirty-four minutes of flight data. Four days to find the plane. Twelve months and a day for the hack. Thirty-one thousand, one hundred dollars in restitution.", "FOUND", 5, tone="hype", show="So the numbers. 34 minutes of flight data. 4 days to find the plane. 12 months and a day for the hack. $31,100 in restitution."),
 G("A man convicted of hacking and passport fraud, still under supervision, is believed to have flown a rented plane out of New Hampshire. What happens next is not in the record yet. Do you think he will ever stand in front of a judge again? Tell us in the comments.", dict(type="end"), clips=("RUSSIA", 1), at=0.4),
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
    if 'Hyacinthe' in item['say']:
        item.setdefault('show', item['say']); item['say'] = item['say'].replace('Saint-Hyacinthe', 'San Yah-sant')
    out.append(item)
json.dump({"label": "SWORN 036 · ANDREW MAHN, THE HACKER AND THE PLANE", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
