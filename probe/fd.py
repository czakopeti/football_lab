import urllib.request, pathlib
out=pathlib.Path("probe/fd"); out.mkdir(exist_ok=True)
for code in ("2425","2526","2627"):
    for div in ("E0","SP1","D1","I1","F1"):
        u=f"https://www.football-data.co.uk/mmz4281/{code}/{div}.csv"
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read()
            (out/f"{code}_{div}.csv").write_bytes(b); print("ok",u,len(b))
        except Exception as e: print("fail",u,e)
