import csv, sqlite3, sys, tomllib
cfg = tomllib.load(open(sys.argv[1], "rb"))
con = sqlite3.connect(cfg["db"])
con.execute("CREATE TABLE IF NOT EXISTS layers (id TEXT, size INTEGER)")
rows = list(csv.reader(open(cfg["csv"])))
if not rows:
    sys.exit(2)
con.executemany("INSERT INTO layers VALUES (?, ?)", rows)
con.commit()
print(f"db={cfg['db']} inserted={len(rows)}")
sys.exit(0)