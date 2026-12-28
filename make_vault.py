import sqlite3

#connect to or create the database
conn = sqlite3.connect("db_forensics/vault.db")
cur = conn.cursor()

#reset tables to run clean cuando sea
cur.executescript("""
DROP TABLE IF EXISTS access_logs;
DROP TABLE IF EXISTS operatives;

CREATE TABLE operatives (
	emp_id TEXT PRIMARY KEY,
	handle TEXT NOT NULL,
	sector TEXT NOT NULL,
	clearance INTEGER
);

CREATE TABLE access_logs (
	log_id INTEGER PRIMARY KEY AUTOINCREMENT,
	emp_id TEXT,
	node_name TEXT,
	action TEXT,
	timestamp TEXT
);
""")

#insert known operatives
operatives_data = [
    ("OP-01", "v.kane", "NetSec", 4),
    ("OP-02", "m.vance", "Logistics", 2),
    ("OP-03", "k.hal", "Archive", 5),
]
cur.executemany("INSERT INTO operatives VALUES (?, ?, ?, ?)", operatives_data)

#insert logs op-99 is rascal
logs_data = [
    ("OP-01", "kamigawa-gw", "SSH_LOGIN", "2026-11-29 01:12:04"),
    ("OP-02", "cargo-bay-4", "DB_READ", "2026-11-29 01:15:22"),
    ("OP-99", "core-vault", "EXFIL_DUMP", "2026-11-29 03:44:10"),
    ("OP-03", "archive-01", "DB_WRITE", "2026-11-29 04:01:55"),
]
cur.executemany(
    "INSERT INTO access_logs (emp_id, node_name, action, timestamp) VALUES (?, ?, ?, ?)",
    logs_data
)

conn.commit()
conn.close()
print("[+] vault.db forged and seeded.")
