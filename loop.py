import sys, json, time, re, subprocess, hashlib, httpx, os
sys.path.insert(0, r"C:\Users\momop\Documents\IITM BDM\TDS\tds-roe\toolkit"); sys.argv = ["x"]; import lab
os.chdir(os.path.dirname(os.path.abspath(__file__)))
U = "https://riansenkatoch.github.io/tds-maze-site/"; tok, _, _ = lab.load(253)
ITEMS = "item,revenue\nidli,1848\ntea,1152\nlassi,957\nsamosa,693\ndosa,250\n"
def push(msg):
    subprocess.run("git add -A && git commit -qm \"%s\" && git push -q" % msg, shell=True)
def wait(path, needle):
    for i in range(30):
        try:
            if needle in httpx.get(U + path + "?r=" + str(time.time()), timeout=10).text: return
        except Exception: pass
        time.sleep(3)
while True:
    c, v = lab.post(tok, "deploy", "verify", {"url": U}); print(v.get("message") if isinstance(v, dict) else v, flush=True)
    if not isinstance(v, dict) or "task" not in v: time.sleep(10); continue
    ask = " ".join(v["task"]["asks"]); n = v["task"]["n"]
    m = re.search(r"releases/v(\d+)\.json", ask); m2 = re.search(r"maze/by-item-(\d+)\.csv", ask)
    if m:
        k = m[1]; json.dump({"code": "tds-0389f9205d", "release": int(k), "items": ["dosa", "idli", "lassi", "samosa", "tea"]}, open(f"releases/v{k}.json", "w"))
        h = open("index.html", encoding="utf-8").read()
        if f"releases/v{k}.json" not in h:
            h = h.replace("</body>", f'<p><a href="releases/v{k}.json">Release v{k}</a></p>\n</body>'); open("index.html", "w", encoding="utf-8").write(h)
        push(f"release v{k}"); wait(f"releases/v{k}.json", "release")
    elif m2:
        k = m2[1]; open(f"maze/by-item-{k}.csv", "w", newline="").write(ITEMS); push(f"by-item {k}"); wait(f"maze/by-item-{k}.csv", "idli")
    elif "SHA256SUMS" in ask:
        time.sleep(11)  # sums file already correct
    else:
        print("UNKNOWN ASK:", ask, flush=True); time.sleep(11)
    time.sleep(1)
