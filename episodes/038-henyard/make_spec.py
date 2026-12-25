#!/usr/bin/env python3
"""Episode 038 — Tiffany Henyard, ex-Dolton mayor: indicted (unsealed Dec 15, 2026, N.D. Ill., Judge Jenkins).
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = [c for f in "abcd" for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))]
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
GROUPS = ("ARREST", "MAYOR", "PROBE", "GEORGIA", "FREEMAN")
SI = "Indictment, U.S. v. Henyard & Woods, N.D. Ill. 1:26-cr-00641 (filed Dec. 10, 2026)"
SV = "U.S. Attorney's Office, N.D. Ill., release, Dec. 15, 2026"
SJ = SV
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
        for pk in ([k] if k in ('FREEMAN', 'GEORGIA') else [k] + [x for x in GROUPS if x != k and x not in ('FREEMAN', 'GEORGIA')]):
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
 C("Tuesday, December fifteenth, twenty twenty-six. Federal agents arrest a former mayor in Atlanta, Georgia.", "ARREST", 3, show="Tuesday, December 15, 2026. Federal agents arrest a former mayor in Atlanta, Georgia."),
 C("Tiffany Henyard. Until twenty twenty-five, the mayor of Dolton, Illinois, a village south of Chicago. Now she is charged, in federal court in Chicago, with conspiracy and theft of government funds.", "ARREST", 4, tone="hype", show="Tiffany Henyard. Until 2025, the mayor of Dolton, Illinois, a village south of Chicago. Now she is charged, in federal court in Chicago, with conspiracy and theft of government funds."),
 C("The indictment accuses her of embezzling public money. Out-of-state trips. Monthly car payments. And three people it says she called the Glam Squad.", "ARREST", 4),
 C("She has not been convicted of anything. The Justice Department says she is presumed innocent. Her lawyer says she looks forward to proving her innocence in court. This is what the indictment actually says.", "ARREST", 4),
 G("This is the case file. The indictment, line by line. The Justice Department's release. And the years of news coverage that came before it.", dict(type="title", kicker="SWORN \u00b7 CASE 038 \u00b7 THE INDICTMENT", title="The Mayor and the Glam Squad", sub="United States v. Henyard and Woods \u00b7 Northern District of Illinois \u00b7 Charged, not convicted")),
 # ---- I THE INDICTMENT
 CH("I", "The Indictment", "ARREST"),
 G("The U.S. Attorney's Office in Chicago announced it on December fifteenth. Tiffany Henyard, who served as Mayor of Dolton and Supervisor of Thornton Township, has been indicted on federal criminal charges for allegedly embezzling government funds for her personal benefit.", doc("r_b", "U.S. ATTORNEY \u00b7 DEC. 15, 2026", "THE ANNOUNCEMENT", SV), clips=("ARREST", 2), at=0.6, show="The U.S. Attorney's Office in Chicago announced it on December 15. Tiffany Henyard, who served as Mayor of Dolton and Supervisor of Thornton Township, has been indicted on federal criminal charges for allegedly embezzling government funds for her personal benefit."),
 C("Henyard served as Dolton's elected mayor from twenty twenty-one to twenty twenty-five. She was the appointed supervisor of Thornton Township from twenty twenty-two to twenty twenty-five.", "MAYOR", 4, show="Henyard served as Dolton's elected mayor from 2021 to 2025. She was the appointed supervisor of Thornton Township from 2022 to 2025."),
 G("She is charged with conspiracy and theft of government funds. So is her boyfriend, Kamal Woods, who was hired as a Thornton Township employee in twenty twenty-two. A separate indictment charges Woods alone with tax offenses.", doc("r_t", "U.S. ATTORNEY \u00b7 DEC. 15, 2026", "THE CHARGES", SV), clips=("ARREST", 1), at=0.7, show="She is charged with conspiracy and theft of government funds. So is her boyfriend, Kamal Woods, who was hired as a Thornton Township employee in 2022. A separate indictment charges Woods alone with tax offenses."),
 G("The indictment was filed on December tenth, under seal, before Judge Lindsay Jenkins. Eleven counts. Count one is a conspiracy, against both of them. Counts two through eleven are theft, and Henyard is named in every one. Woods is named in count five.", doc("i_cap", "INDICTMENT \u00b7 CASE 1:26-CR-00641", "THE CAPTION", SI), clips=("ARREST", 1), at=0.7, show="The indictment was filed on December 10, under seal, before Judge Lindsay Jenkins. Eleven counts. Count one is a conspiracy, against both of them. Counts two through eleven are theft, and Henyard is named in every one. Woods is named in count five."),
 C("The agencies behind it are the FBI, the Postal Inspection Service, IRS Criminal Investigation, and the Illinois Attorney General. U.S. Attorney Andrew Boutros said, quote, public funds exist to serve the people, not to enrich those entrusted to manage them. End quote.", "ARREST", 5, show="The agencies behind it are the FBI, the Postal Inspection Service, IRS Criminal Investigation, and the Illinois Attorney General. U.S. Attorney Andrew Boutros said, quote, \"Public funds exist to serve the people, not to enrich those entrusted to manage them.\" End quote."),
 G("The release carries the standard warning. An indictment is not evidence of guilt. The defendants are presumed innocent, and the government has the burden of proving guilt beyond a reasonable doubt.", doc("r_c", "U.S. ATTORNEY \u00b7 DEC. 15, 2026", "PRESUMED INNOCENT", SV)),
 C("Here is the ceiling on paper. The conspiracy count carries up to five years. Each of the ten theft counts carries up to ten. Add them up, and the statutory maximum is one hundred five years. That is a legal limit, not a prediction. If there were a conviction, a judge would set the sentence, under federal law and advisory guidelines.", "ARREST", 5, tone="hype", show="Here is the ceiling on paper. The conspiracy count carries up to 5 years. Each of the 10 theft counts carries up to 10. Add them up, and the statutory maximum is 105 years. That is a legal limit, not a prediction. If there were a conviction, a judge would set the sentence, under federal law and advisory guidelines."),
 # ---- II THE GLAM SQUAD
 CH("II", "The Glam Squad", "MAYOR"),
 G("The indictment says Henyard referred to three people as, quote, the Glam Squad. Individual B did her hair. Individual C did her makeup. Individual D styled her wardrobe. The indictment does not name them.", doc("i_ids", "INDICTMENT \u00b7 PARAGRAPH 1(g)\u2013(j)", "WHO WAS WHO", SI), clips=("MAYOR", 2), at=0.55, show="The indictment says Henyard referred to three people as \"the Glam Squad.\" Individual B did her hair. Individual C did her makeup. Individual D styled her wardrobe. The indictment does not name them."),
 G("Between November twenty twenty-two and March twenty twenty-three, the indictment says, Henyard told Keith Freeman to pay them with Thornton Township funds. The total, about eight thousand eight hundred twenty-two dollars. About six thousand nine hundred twenty-seven of it in January and February twenty twenty-three alone.", doc("i_glam", "INDICTMENT \u00b7 PARAGRAPH 33", "THE GLAM SQUAD PAYMENTS", SI), clips=("MAYOR", 2), at=0.6, show="Between November 2022 and March 2023, the indictment says, Henyard told Keith Freeman to pay them with Thornton Township funds. The total, about $8,822. About $6,927 of it in January and February 2023 alone."),
 G("Eight thousand eight hundred twenty-two dollars. That is the number the indictment puts on the Glam Squad.", dict(type="stat", kicker="INDICTMENT \u00b7 PARAGRAPH 33", value="$8,822", label="paid to the \"Glam Squad\" from Thornton Township funds, Nov. 2022 \u2013 Mar. 2023, the indictment alleges", src=SI), tone="hype", show="$8,822. That is the number the indictment puts on the Glam Squad."),
 C("How was it paid? The indictment says Henyard had Freeman tell the three to invoice the township for, quote, professional services. It says that was to conceal what the money was for.", "MAYOR", 4, show="How was it paid? The indictment says Henyard had Freeman tell the three to invoice the township for \"professional services.\" It says that was to conceal what the money was for."),
 G("And in April twenty twenty-three, the indictment says, Henyard caused her hairstylist to be hired by Thornton Township as an administrative assistant, and paid by the township, despite performing no work other than hair styling services for Henyard.", doc("i_hair", "INDICTMENT \u00b7 PARAGRAPH 35", "THE HIRE", SI), clips=("MAYOR", 2), at=0.6, tone="hype", show="And in April 2023, the indictment says, Henyard caused her hairstylist to be hired by Thornton Township as an administrative assistant, and paid by the township, despite performing no work other than hair styling services for Henyard."),
 C("Count six covers it. The charge is that she embezzled, stole, or misapplied five thousand dollars or more of Thornton Township money, namely, public funds spent on her personal hair, makeup, and wardrobe styling.", "MAYOR", 4, show="Count six covers it. The charge is that she embezzled, stole, or misapplied $5,000 or more of Thornton Township money, namely, public funds spent on her personal hair, makeup, and wardrobe styling."),
 # ---- III THE TRIPS
 CH("III", "Vegas, Portland, New York", "ARREST"),
 G("The biggest part of the indictment is travel. Henyard, it says, had staff plan trips to out-of-state conferences that were not related to her duties. It says public funds paid for her first-class airfare, her hotel rooms, and her meals. And for airfare, hotels, and meals for her security detail and other officials.", doc("i_means", "INDICTMENT \u00b7 PARAGRAPH 3", "FOUR WAYS, THE INDICTMENT ALLEGES", SI), clips=("MAYOR", 2), at=0.55),
 G("And on top of the paid trips, the indictment says, Henyard and other officials collected a pre-tax per diem of six hundred dollars a day.", doc("i_perdiem", "INDICTMENT \u00b7 PARAGRAPH 6", "THE PER DIEM", SI), clips=("MAYOR", 1), at=0.6, show="And on top of the paid trips, the indictment says, Henyard and other officials collected a pre-tax per diem of $600 a day."),
 C("Trip one. Las Vegas, May twenty twenty-three, for a shopping center industry conference. The indictment says she did not attend significant portions of it. It says she appeared briefly, and had photographs taken, quote, to have proof that she attended.", "MAYOR", 5, show="Trip one. Las Vegas, May 2023, for a shopping center industry conference. The indictment says she did not attend significant portions of it. It says she appeared briefly, and had photographs taken, quote, \"to have proof that she attended.\""),
 G("The indictment says on or about May twenty-second, Henyard had her assistant buy ten tickets to a Jabbawockeez dance show with a Dolton credit card. Cost, about one thousand two hundred five dollars.", doc("i_tix", "INDICTMENT \u00b7 PARAGRAPHS 14 AND 41(c)\u2013(d)", "THE SHOW TICKETS", SI), clips=("MAYOR", 2), at=0.55, tone="hype", show="The indictment says on or about May 22, Henyard had her assistant buy 10 tickets to a Jabbawockeez dance show with a Dolton credit card. Cost, about $1,205."),
 G("The next day, it says, about nine tickets to a comedy, magic, and mind-reading show called The Mentalist. Same Dolton credit card. About six hundred seven dollars.", doc("i_tix", "INDICTMENT \u00b7 PARAGRAPHS 15 AND 41(c)\u2013(d)", "THE MENTALIST TICKETS", SI), clips=("MAYOR", 2), at=0.55, show="The next day, it says, about 9 tickets to a comedy, magic, and mind-reading show called The Mentalist. Same Dolton credit card. About $607."),
 C("Trip two. Portland, Oregon, in July twenty twenty-three. A conference called Her Voice. The indictment describes it as a prayer and revival conference. It says the group did not attend significant portions of it, and that Henyard had photographs taken during her brief appearances.", "MAYOR", 5, show="Trip two. Portland, Oregon, in July 2023. A conference called Her Voice. The indictment describes it as a prayer and revival conference. It says the group did not attend significant portions of it, and that Henyard had photographs taken during her brief appearances."),
 G("Trip three. New York City, October twenty twenty-three. A Tax Executives Institute conference. The indictment says that after the group arrived, they were told it was an exclusive event for tax professionals, and that Henyard was not eligible to attend.", doc("i_conf", "INDICTMENT \u00b7 PARAGRAPH 25", "THE TAX CONFERENCE", SI), clips=("MAYOR", 2), at=0.55, show="Trip three. New York City, October 2023. A Tax Executives Institute conference. The indictment says that after the group arrived, they were told it was an exclusive event for tax professionals, and that Henyard was not eligible to attend."),
 G("Then, the indictment says, Henyard and Freeman consulted a lawyer. The lawyer told them they could return to Illinois and repay the expenses, or attend another conference tied to municipal business. Instead, the indictment says, they caused the group to stay in New York City and complete the trip without any municipal purpose.", doc("i_conf", "INDICTMENT \u00b7 PARAGRAPH 25", "THE LAWYER'S ADVICE", SI), clips=("MAYOR", 2), at=0.6),
 G("The indictment says staff then searched the internet for other conferences in the area, and registered the group for one on quantum technology, with sessions on post-quantum cryptography.", doc("i_search", "INDICTMENT \u00b7 PARAGRAPH 26", "A NEW CONFERENCE", SI), clips=("MAYOR", 1), at=0.6),
 C("Counts seven through eleven are the trips. Las Vegas. Portland, charged once for Dolton money and once for Thornton money. New York, charged the same two ways.", "MAYOR", 4),
 # ---- IV THE SUV AND THE FOUNDATION
 CH("IV", "The Car and the Foundation", "MAYOR"),
 G("Then there is the car. The indictment says Thornton Township bought two SUVs on or about March twenty-third, twenty twenty-two. A Chevy Tahoe and a Ford Expedition. They were for Henyard's transportation as supervisor, and for her personal use, it says.", doc("i_suv", "INDICTMENT \u00b7 PARAGRAPHS 30 AND 41(p)\u2013(q)", "THE SUVs", SI), clips=("MAYOR", 2), at=0.55, show="Then there is the car. The indictment says Thornton Township bought two SUVs on or about March 23, 2022. A Chevy Tahoe and a Ford Expedition. They were for Henyard's transportation as supervisor, and for her personal use, it says."),
 G("And at the same time, the indictment says, she received a monthly stipend of about one thousand one hundred five dollars for vehicle expenses she never incurred. It says township policy let a supervisor choose a township car or a stipend for her own vehicle, not both.", dict(type="big", kicker="INDICTMENT \u00b7 PARAGRAPHS 1(r), 30", lines=["The indictment alleges:|a township car,|and a monthly stipend|for expenses she never incurred."], src=SI), show="And at the same time, the indictment says, she received a monthly stipend of about $1,105 for vehicle expenses she never incurred. It says township policy let a supervisor choose a township car or a stipend for her own vehicle, not both."),
 G("The total, the indictment says, from April twenty twenty-two to April twenty twenty-five, was about forty thousand eight hundred ninety-one dollars. Counts two, three, and four cover the payments in twenty twenty-two, twenty twenty-three, and twenty twenty-four.", dict(type="stat", kicker="INDICTMENT \u00b7 PARAGRAPH 31", value="$40,891", label="in vehicle reimbursement payments, Apr. 2022 \u2013 Apr. 2025, the indictment alleges", src=SI), tone="hype", show="The total, the indictment says, from April 2022 to April 2025, was about $40,891. Counts two, three, and four cover the payments in 2022, 2023, and 2024."),
 C("The last set of allegations is about a charity. The Justice Department says Henyard and Woods operated a nonprofit called the Tiffany Henyard Cares Foundation. The Illinois Attorney General's charity bureau told it in April twenty twenty-four to stop soliciting donations, according to the Tribune, as quoted by Capitol Fax.", "MAYOR", 4, show="The last set of allegations is about a charity. The Justice Department says Henyard and Woods operated a nonprofit called the Tiffany Henyard Cares Foundation. The Illinois Attorney General's charity bureau told it in April 2024 to stop soliciting donations, according to the Tribune, as quoted by Capitol Fax."),
 G("Back in September twenty twenty-two, the indictment says, Henyard caused the Thornton Township board to approve a ten-thousand-dollar donation to that foundation. The indictment says she and Woods never intended to use it on foundation expenses, but to misappropriate it for personal purposes.", doc("i_found", "INDICTMENT \u00b7 PARAGRAPH 39", "THE $10,000 DONATION", SI), clips=("MAYOR", 2), at=0.55, tone="hype", show="Back in September 2022, the indictment says, Henyard caused the Thornton Township board to approve a $10,000 donation to that foundation. The indictment says she and Woods never intended to use it on foundation expenses, but to misappropriate it for personal purposes."),
 C("It says she and Freeman ignored legal advice, and left the donation off the meeting agenda, listing it only as a line item on the monthly bill list. The indictment says the check was issued on or about September twenty-eighth, and deposited on or about October third. That is count five, and Woods is charged in it too.", "MAYOR", 4, show="It says she and Freeman ignored legal advice, and left the donation off the meeting agenda, listing it only as a line item on the monthly bill list. The indictment says the check was issued on or about September 28, and deposited on or about October 3. That is count five, and Woods is charged in it too."),
 C("Woods faces separate charges, too. His own indictment has four counts. It accuses him of filing a false twenty twenty-one tax return that reported eighty-five thousand dollars of income, when he received substantially more. Of attempting to evade tax for twenty twenty-three. And of failing to file returns for twenty twenty-three and twenty twenty-four. Woods is presumed innocent.", "MAYOR", 4, show="Woods faces separate charges, too. His own indictment has 4 counts. It accuses him of filing a false 2021 tax return that reported $85,000 of income, when he received substantially more. Of attempting to evade tax for 2023. And of failing to file returns for 2023 and 2024. Woods is presumed innocent."),
 # ---- V THE YEARS BEFORE
 CH("V", "The Years Before", "PROBE"),
 C("Henyard won the Dolton mayor's race in April twenty twenty-one with about eighty-two percent of the vote, CBS reported. In March twenty twenty-two she was also named supervisor of Thornton Township.", "MAYOR", 4, show="Henyard won the Dolton mayor's race in April 2021 with about 82 percent of the vote, CBS reported. In March 2022 she was also named supervisor of Thornton Township."),
 C("By twenty twenty-four, the village's finances were under scrutiny. On April nineteenth, FBI agents were at Dolton Village Hall, ABC7 reported, with subpoenas for personnel and business records. An FBI spokesperson said agents were conducting court-authorized law enforcement activity.", "PROBE", 5, tone="hype", show="By 2024, the village's finances were under scrutiny. On April 19, FBI agents were at Dolton Village Hall, ABC7 reported, with subpoenas for personnel and business records. An FBI spokesperson said agents were conducting court-authorized law enforcement activity."),
 C("Earlier that month, Dolton's trustees had hired former Chicago mayor Lori Lightfoot to investigate how the village spent its money. Lightfoot said, quote, I will follow the facts where they lead, without bias. End quote.", "PROBE", 4, show="Earlier that month, Dolton's trustees had hired former Chicago mayor Lori Lightfoot to investigate how the village spent its money. Lightfoot said, quote, \"I will follow the facts where they lead, without bias.\" End quote."),
 C("Her initial findings came out on August eighth, twenty twenty-four. Lightfoot said Dolton's general fund was about three point six five million dollars in the red, and that five hundred eighty-nine checks worth more than six million dollars had been approved but not sent, ABC7 reported.", "PROBE", 5, show="Her initial findings came out on August 8, 2024. Lightfoot said Dolton's general fund was about $3.65 million in the red, and that 589 checks worth more than $6 million had been approved but not sent, ABC7 reported."),
 C("Henyard lost the Democratic primary for mayor in February twenty twenty-five. Jason House beat her, about eighty-eight percent to twelve percent.", "PROBE", 4, show="Henyard lost the Democratic primary for mayor in February 2025. Jason House beat her, about 88 percent to 12 percent."),
 C("By twenty twenty-six she was living in the Atlanta area, and running as a Republican for the Fulton County Commission. She was unopposed in the May primary, the Washington Examiner reported. In November, the AJC reported, she lost to Democrat Helen Willis.", "GEORGIA", 5, show="By 2026 she was living in the Atlanta area, and running as a Republican for the Fulton County Commission. She was unopposed in the May primary, the Washington Examiner reported. In November, the AJC reported, she lost to Democrat Helen Willis."),
 C("And the man the indictment keeps naming is Keith Freeman, Dolton's former village administrator. The indictment calls him her de facto chief of staff. In March twenty twenty-six he pleaded guilty in a separate case, to bankruptcy fraud and filing a false tax return, the Tribune reported. His plea indicates he is cooperating with authorities, Patch reported, citing WGN.", "FREEMAN", 5, tone="hype", show="And the man the indictment keeps naming is Keith Freeman, Dolton's former village administrator. The indictment calls him her de facto chief of staff. In March 2026 he pleaded guilty in a separate case, to bankruptcy fraud and filing a false tax return, the Tribune reported. His plea indicates he is cooperating with authorities, Patch reported, citing WGN."),
 C("The Henyard indictment alleges that Freeman was part of the conspiracy. WTTW reported he is not charged in this case.", "FREEMAN", 4),
 # ---- VI WHAT COMES NEXT
 CH("VI", "What Comes Next", "ARREST"),
 C("Henyard and Woods made their first court appearance in Atlanta the day of the arrest. NBC Chicago reported that her attorney, Beau Brindley, said both were granted bond.", "ARREST", 4),
 C("Brindley said, quote, Tiffany Henyard looks forward to challenging these charges and proving her innocence in court. End quote. Their next appearance is in Chicago on January fifth, ABC7 reported.", "ARREST", 5, show="Brindley said, quote, \"Tiffany Henyard looks forward to challenging these charges and proving her innocence in court.\" End quote. Their next appearance is in Chicago on January 5, ABC7 reported."),
 C("So, the numbers. Eleven counts. The indictment alleges about eight thousand eight hundred dollars for the Glam Squad. About forty thousand nine hundred in car payments. A ten-thousand-dollar donation. Three trips. By our math, the maximums on paper add up to one hundred five years.", "ARREST", 5, tone="hype", show="So, the numbers. 11 counts. The indictment alleges about $8,800 for the Glam Squad. About $40,900 in car payments. A $10,000 donation. 3 trips. By our math, the maximums on paper add up to 105 years."),
 G("Prosecutors have put their allegations on paper. None of them has been proven in court. Her lawyer says she will challenge them. Does this indictment change how you see her? Tell us in the comments.", dict(type="end"), clips=("ARREST", 2), at=0.2),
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
    if 'show' in item:
        for _a, _b in (('Jabbawockeez', 'Jabba-wokeez'), ('Boutros', 'Boo-tros')): item['say'] = item['say'].replace(_a, _b)
    out.append(item)
json.dump({"label": "SWORN 038 · TIFFANY HENYARD, THE INDICTMENT", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")

