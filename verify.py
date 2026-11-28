"""wait for the live site to contain needle (optional), then POST deploy/verify; print result + next asks.
python verify.py [needle]"""
import sys, time, json, httpx
sys.path.insert(0, r"C:\Users\momop\Documents\IITM BDM\TDS\tds-roe\toolkit"); argv = sys.argv[:]; sys.argv = ["x"]; import lab
URL = "https://riansenkatoch.github.io/tds-maze-site/"
PATH = sys.argv[2] if len(sys.argv) > 2 else ""
needle = argv[1] if len(argv) > 1 else "tds-0389f9205d"
tok, _, _ = lab.load(253)
for i in range(60):
    try:
        r = httpx.get(URL + PATH + "?t=" + str(time.time()), timeout=15, headers={"Cache-Control": "no-cache"})
        if r.status_code == 200 and needle in r.text: print("live after", i * 5, "s"); break
    except Exception: pass
    time.sleep(5)
for k in range(3):
    c, v = lab.post(tok, "deploy", "verify", {"url": URL})
    print("VERIFY", c, json.dumps(v)[:1500])
    if c == 429 or (isinstance(v, dict) and v.get("retry_after_ms")): time.sleep(11); continue
    break
c, t = lab.post(tok, "deploy", "task"); print("TASK", json.dumps(t)[:2500])
