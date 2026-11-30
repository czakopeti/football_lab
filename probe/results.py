import json, urllib.request
SLUGS={"eng.1":"Premier League","esp.1":"La Liga","ger.1":"Bundesliga","ita.1":"Serie A","fra.1":"Ligue 1"}
out=[]
for d in ["20261127","20261128","20261129","20261130"]:
    for s,lab in SLUGS.items():
        u=f"https://site.api.espn.com/apis/site/v2/sports/soccer/{s}/scoreboard?dates={d}"
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=30))
        except Exception as e: print("fail",s,d,e); continue
        for ev in j.get("events",[]):
            c=ev["competitions"][0]; t={x["homeAway"]:x for x in c["competitors"]}
            out.append({"lg":lab,"date":ev["date"],"h":t["home"]["team"]["displayName"],"a":t["away"]["team"]["displayName"],
                        "hs":t["home"].get("score"),"as":t["away"].get("score"),"state":c["status"]["type"]["name"]})
json.dump(out,open("probe/results.json","w"),indent=0,ensure_ascii=False); print(len(out))
