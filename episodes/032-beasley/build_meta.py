import json,datetime
P=json.load(open('footage_pool.json'));import os
skip=set(json.load(open('skip.json')))
used={}
for c in P:
    if c['name'] in skip: continue
    used.setdefault(c['src'],c)
src=[
["Press release, U.S. Attorney's Office E.D.N.Y.: Former NBA Player Pleads Guilty (Dec. 9, 2026)","https://www.justice.gov/usao-edny/pr/former-national-basketball-association-player-pleads-guilty-bribery-and-fraudulent"],
["Press release, U.S. Attorney's Office E.D.N.Y.: Former NBA Players, Player Agent and Three Others Charged (Jun. 29, 2026)","https://www.justice.gov/usao-edny/pr/former-national-basketball-association-players-current-player-agent-and-three-other"],
["ESPN, Dec. 9, 2026: Malik Beasley pleads guilty","https://www.espn.com/nba/story/_/id/50734635/malik-beasley-pleads-guilty-altering-play-help-gamblers"],
["L.A. Magazine, Dec. 9, 2026: plea agreement details","https://lamag.com/crimeinla/malik-beasley-pleads-guilty-admits-to-rigging-his-own-nba-performance/"],
["Front Office Sports, Dec. 9, 2026","https://frontofficesports.com/article/malik-beasley-guilty-plea/"],
["ABC News, Dec. 9, 2026","https://abcnews.com/US/former-nba-player-malik-beasley-pleads-guilty-federal/story?id=138798775"],
["CBS News, Jun. 29, 2026: indictment","https://www.cbsnews.com/news/nba-malik-beasley-ed-davis-indicted-illegal-sports-gambling/"],
["SportsBettingDime, Dec. 10, 2026: Ed Davis plea","https://www.sportsbettingdime.com/news/industry/former-nba-player-ed-davis-pleads-guilty-for-role-in-sports-betting-scheme/"],
]
for s,c in used.items():
    d=datetime.date.fromisoformat(c['date'])
    src.append([f"Footage: {c['outlet']}, \"{c['title']}\" (posted {c['date']})",f"https://youtu.be/{s}"])
M={
"channel":"sworn",
"title":"Malik Beasley Pleads Guilty in Gambling-Debt Bribery Case",
"title_alternatives":["Malik Beasley PLEADS GUILTY: Took Bribes to Fix His Own NBA Stats","Malik Beasley, NBA Vet, PLEADED GUILTY: 24–30 Months Estimated"],
"summary":"On Dec 9, 2026 former NBA guard Malik Beasley pleaded guilty in federal court in Brooklyn to one count of wire fraud conspiracy. The Justice Department says he accepted bribes, typically as gambling debts reduced or paid off, to fix his own performance in Milwaukee Bucks games in 2024 for bettors. Ed Davis, a former NBA player the government calls the gatekeeper, pleaded guilty a day later. ESPN reported sentencing is set for Oct. 21, 2027, with a guideline estimate of 24 to 30 months. This video walks through the indictment, the plea and real news footage. (U.S. v. Beasley et al., E.D.N.Y., No. 26-CR-190.)",
"question":"Beasley's lawyers called the plea 'a day of atonement'. Prosecutors say he fixed his own stats for bribes. Is 24–30 months enough? Tell us in the comments.",
"hashtags":"#MalikBeasley #NBA #sportsbetting #courtcase #documentary",
"tags":["Malik Beasley","Malik Beasley pleads guilty","Malik Beasley NBA","NBA betting scandal","Ed Davis","Ed Davis pleads guilty","Terry Rozier","Damon Jones","NBA gambling case","wire fraud conspiracy","sports betting fraud","federal court Brooklyn","court case"],
"sources":src,
"photo_credit":"Photo: Malik Beasley (cropped).jpg, All-Pro Reels, CC BY-SA 2.0 via Wikimedia Commons"}
json.dump(M,open('meta.json','w'),indent=1,ensure_ascii=False)
print(len(src))
