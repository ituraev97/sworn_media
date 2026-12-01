import sys
from PIL import Image, ImageDraw, ImageFont
T=["Malibu Woman and Former Actress Sentenced to 18 Months in Federal Prison for Helping Her Fraudster Boyfriend Flee the U.S. Rather than Face Prison Time",
"",
"U.S. Attorney's Office, Central District of California · Monday, November 30, 2026",
"",
"From June 2025 to September 2025, Manera assisted Fritsch with the purpose of hindering and preventing Fritsch's apprehension and punishment, including by lying to FBI special agents that she hadn't spoken to Fritsch within a day of his scheduled June 2 hearing.",
"",
"Manera also made at least 10 payments from June 2025 to September 2025 totaling approximately $7,475 to a third party, knowing that Fritsch was hiding out at that third party's home. She also authorized a $534 charge to her bank account for Fritsch to stay at a hotel in Mexico.",
"",
"In September 2025, she searched the internet on Fritsch's behalf for information on how he could leave Mexico and travel to his native Germany. Germany generally prohibits the extradition of its citizens.",
"",
"In October 2025, Fritsch was sentenced in absentia to 15 years in federal prison, fined $35,000, and ordered to pay $26,806,901 in restitution. In April 2026, the Ninth Circuit Court of Appeals dismissed Fritsch's appeal due to his fugitive status, because a fugitive criminal defendant is generally not entitled to a decision on the merits of his claims."]
W,H=1700,2700
im=Image.new("RGB",(W,H),(243,238,227)); d=ImageDraw.Draw(im)
fb=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",50)
ft=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",58)
def wrap(t,f,w):
    out=[];line=""
    for wd in t.split():
        if d.textlength(line+" "+wd,font=f)>w: out.append(line);line=wd
        else: line=(line+" "+wd).strip()
    out.append(line);return out
y=120
for k,t in enumerate(T):
    f=ft if k==0 else fb
    for ln in (wrap(t,f,W-240) if t else [""]):
        d.text((120,y),ln,font=f,fill=(20,24,40)); y+=int(f.size*1.35)
im.crop((0,0,W,min(H,y+120))).save("img/doj_nov30.jpg",quality=92); print(y)
