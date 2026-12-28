import os
import sys
import random
import sqlite3
import argparse
from datetime import datetime, timedelta

DEFAULT_DB_PATH = os.path.join("db_forensics", "genizah_09.db")
SEED = 99809

SCHEMA_SQL = """
PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS choristers;
DROP TABLE IF EXISTS bus_telemetry;
DROP TABLE IF EXISTS serekh_audit_log;
DROP TABLE IF EXISTS copper_scroll_ledger;
DROP TABLE IF EXISTS genizah_quarantine;

CREATE TABLE choristers (
    chorister_id    TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    role            TEXT NOT NULL,
    faction         TEXT NOT NULL,
    station         TEXT NOT NULL,
    augmetic_hz     REAL NOT NULL,
    clearance_tier  INTEGER NOT NULL,
    status          TEXT NOT NULL,
    core_identifier TEXT NOT NULL
);

CREATE TABLE bus_telemetry (
    telemetry_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp       TEXT NOT NULL,
    bus_id          TEXT NOT NULL,
    reported_temp_c REAL NOT NULL,
    actual_temp_c   REAL NOT NULL,
    voltage_v       REAL NOT NULL,
    carrier_hz      REAL NOT NULL,
    outbound_target TEXT NOT NULL,
    payload_hash    TEXT,
    notes           TEXT
);

CREATE TABLE serekh_audit_log (
    log_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp       TEXT NOT NULL,
    actor_id        TEXT NOT NULL,
    terminal_id     TEXT NOT NULL,
    source_ip       TEXT NOT NULL,
    device_mac      TEXT NOT NULL,
    action          TEXT NOT NULL,
    target_resource TEXT NOT NULL,
    signing_salt    TEXT NOT NULL,
    status          TEXT NOT NULL
);

CREATE TABLE copper_scroll_ledger (
    entry_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    vault_code      TEXT NOT NULL,
    record_type     TEXT NOT NULL,
    ref_code        TEXT NOT NULL,
    submitted_by    TEXT NOT NULL,
    approved_by     TEXT NOT NULL,
    timestamp       TEXT NOT NULL,
    summary         TEXT NOT NULL
);

CREATE TABLE genizah_quarantine (
    quarantine_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    buried_cycle    TEXT NOT NULL,
    sector_tag      TEXT NOT NULL,
    fragment_seq    INTEGER,
    source_node     TEXT NOT NULL,
    entropy_score   REAL NOT NULL,
    raw_payload     TEXT NOT NULL
);

CREATE INDEX idx_telemetry_time ON bus_telemetry(timestamp);
CREATE INDEX idx_telemetry_bus  ON bus_telemetry(bus_id);
CREATE INDEX idx_audit_time     ON serekh_audit_log(timestamp);
CREATE INDEX idx_audit_actor    ON serekh_audit_log(actor_id);
CREATE INDEX idx_quarantine_tag ON genizah_quarantine(sector_tag);
"""


def _fmt_cycle(dt: datetime) -> str:
    """Formats timestamps in Cycle 998 sortable notation: '998-MM-DD HH:MM:SS'."""
    return f"998-{dt.strftime('%m-%d %H:%M:%S')}"


def _build_choristers():
    """Returns 28 Iron Choir personnel (6 core conspiracy actors + 22 background staff)."""
    return [
        # --- CORE CASE ACTORS ---
        ("MEB-001",  "Malachi-01",  "High Mebaqqer",     "Rigidist",      "Upper Synod Chamber",       60.0, 7, "ACTIVE",         "MEB-001-SYNOD-ROOT-984"),
        ("MEB-009",  "Elihu-09",    "Mebaqqer-Juris",    "Rigidist",      "Tribunal Wing B",           60.0, 6, "ACTIVE",         "3874752938456293458320459i3745.234"),
        ("MSK-004",  "Zadok-04",    "Senior Maskil",     "Copper-Reader", "Archive Deck 04",           60.0, 6, "SILENT_RETREAT", "MSK-004-COPPER-KEEPER-441"),
        ("MSK-012",  "Tzadok-12",   "Maskil-Archivist",  "Copper-Reader", "Outer-Wall Scraping",       60.0, 5, "REASSIGNED",     "MSK-012-PESHER-AUDIT-012"),
        ("SYN-003",  "Nadab-03",    "Synod Scribe",      "Rigidist",      "Upper Synod Annex",         60.0, 5, "ACTIVE",         "SYN-003-MALACHI-AIDE-771"),
        ("CHOR-009", "Shoshana",    "Chorister",         "Unaligned",     "Sub-Level 09 // Genizah",   50.0, 2, "BIOMET_NULL",    "CHOR-234072348025234ii2342355"),

        # --- QUIETIST ENGINEERS & SUB-LEVEL MAINTENANCE ---
        ("CHOR-014", "Berekiah-14", "Shunt-Bearer",      "Quietist",      "Sub-Level 08 Cooling",      60.0, 3, "ACTIVE",         "CHOR-014-VESPER-PIPE-104"),
        ("CHOR-019", "Hilkiah-19",  "Shunt-Bearer",      "Quietist",      "Sub-Level 09 Conduit",      60.0, 3, "ACTIVE",         "CHOR-019-VESPER-PIPE-119"),
        ("CHOR-022", "Neriah-22",   "Chorister",         "Quietist",      "Sub-Level 07 Sump",         60.0, 2, "ACTIVE",         "CHOR-022-FERRUM-STD-202"),
        ("CHOR-027", "Seraiah-27",  "Shunt-Bearer",      "Quietist",      "Sub-Level 08 Cooling",      60.0, 3, "ACTIVE",         "CHOR-027-VESPER-PIPE-227"),
        ("CHOR-031", "Micaiah-31",  "Chorister",         "Quietist",      "Foundry-Zero Kiln",         60.0, 2, "ACTIVE",         "CHOR-031-FERRUM-STD-311"),
        ("CHOR-038", "Elnathan-38", "Shunt-Bearer",      "Quietist",      "Sub-Level 06 Busway",       60.0, 3, "ACTIVE",         "CHOR-038-VESPER-PIPE-380"),

        # --- COPPER-READERS & ARCHIVISTS ---
        ("MSK-007",  "Baruch-07",   "Maskil-Archivist",  "Copper-Reader", "Archive Deck 04",           60.0, 5, "ACTIVE",         "MSK-007-SCROLL-INDEX-077"),
        ("MSK-015",  "Hananiah-15", "Maskil-Archivist",  "Copper-Reader", "Archive Deck 05",           60.0, 4, "ACTIVE",         "MSK-015-SCROLL-INDEX-155"),
        ("MSK-018",  "Kolaiah-18",  "Maskil-Archivist",  "Copper-Reader", "Sub-Vault 04",              60.0, 4, "ACTIVE",         "MSK-018-SCROLL-INDEX-188"),
        ("CHOR-041", "Jehudi-41",   "Chorister",         "Copper-Reader", "Archive Deck 05",           60.0, 3, "ACTIVE",         "CHOR-041-PESHER-CLK-410"),
        ("CHOR-045", "Gemariah-45", "Chorister",         "Copper-Reader", "Archive Deck 04",           60.0, 3, "ACTIVE",         "CHOR-045-PESHER-CLK-451"),

        # --- RIGIDIST TRIBUNAL & SYNOD STAFF ---
        ("MEB-002",  "Pashhur-02",  "Mebaqqer-Juris",    "Rigidist",      "Tribunal Wing A",           60.0, 6, "ACTIVE",         "MEB-002-STONE-HASH-002"),
        ("MEB-005",  "Azariah-05",  "Mebaqqer-Juris",    "Rigidist",      "Tribunal Wing B",           60.0, 6, "ACTIVE",         "MEB-005-STONE-HASH-005"),
        ("SYN-006",  "Abihu-06",    "Synod Scribe",      "Rigidist",      "Upper Synod Chamber",       60.0, 5, "ACTIVE",         "SYN-006-SYNOD-SPOOL-066"),
        ("SYN-011",  "Shemaiah-11", "Synod Scribe",      "Rigidist",      "Upper Synod Annex",         60.0, 4, "ACTIVE",         "SYN-011-SYNOD-SPOOL-111"),
        ("CHOR-052", "Zephaniah-52","Chorister",         "Rigidist",      "Tier-02 Choir Loft",        60.0, 3, "ACTIVE",         "CHOR-052-PARITY-STD-520"),
        ("CHOR-059", "Gedaliah-59", "Chorister",         "Rigidist",      "Infirmary Wing C",          60.0, 3, "ACTIVE",         "CHOR-059-INFIRMARY-590"),

        # --- GENERAL INVENTORY / NIGHT ROTATION / EXCOMMUNICATED ---
        ("CHOR-063", "Uriah-63",    "Chorister",         "Unaligned",     "Logistics Bay 02",          60.0, 2, "ACTIVE",         "CHOR-063-INVENTORY-630"),
        ("CHOR-068", "Maaseiah-68", "Chorister",         "Unaligned",     "Logistics Bay 02",          60.0, 2, "ACTIVE",         "CHOR-068-INVENTORY-680"),
        ("CHOR-074", "Jaazaniah-74","Chorister",         "Unaligned",     "Sub-Level 07 Sump",         60.0, 2, "ACTIVE",         "CHOR-074-BURIAL-ROT-740"),
        ("CHOR-081", "Pelatiah-81", "Chorister",         "Copper-Reader", "Sub-Level 09 // Genizah",   60.0, 2, "REASSIGNED",     "CHOR-081-PREV-GEN09-810"),
        ("FORK-000", "Vaelen-Null", "Apostate Architect","Forked Sect",   "UNINDEXED [3Q15-61]",       50.0, 0, "EXCOMMUNICATED", "ISH-HA-KAZAV-PYRE-SCHISM"),
    ]


def _build_telemetry(rng: random.Random):
    """
    Generates ~155 bus_telemetry rows:
      - Routine 60Hz heartbeats across BUS-01 through BUS-08
      - Full Act I (First Contact), False Quietus parasitic creep, and Act II (Reawaken)
        on BUS-09 including the exact 14-second 0x9F4E_VAELEN_ACK transfer to 3Q15::VAULT_61.
    """
    rows = []
    base = datetime(2026, 7, 14, 7, 30, 0)

    # Routine mundane bus traffic across Watch IV (07:30 -> 09:35)
    normal_buses = ["BUS-01", "BUS-02", "BUS-03", "BUS-04", "BUS-05", "BUS-06", "BUS-07", "BUS-08"]
    routine_notes = [
        "SEVENTH_VERSE_HEARTBEAT_OK",
        "COOLANT_FLOW_NOMINAL",
        "PARITY_HASH_MATCH_[....]",
        "SHIFT_HANDOFF_SYNC",
        "ST_ORIN_WATCHDOG_ALIVE",
        "GENIZAH_SEAL_PRESSURE_OK",
    ]

    for i in range(125):
        dt = base + timedelta(seconds=rng.randint(0, 7500))
        bus = rng.choice(normal_buses)
        temp = round(rng.uniform(20.4, 24.8), 1)
        volt = round(rng.uniform(23.8, 24.2), 1)
        hz = round(60.0 + rng.uniform(-0.02, 0.02), 2)
        hsh = f"0x{rng.randint(0x1000, 0xFFFF):04X}_ORIN_OK"
        rows.append((
            _fmt_cycle(dt), bus, temp, round(temp + rng.uniform(-0.3, 0.4), 1),
            volt, hz, "LOCAL", hsh, rng.choice(routine_notes)
        ))

    # --- SMOKING GUN TIMELINE ON BUS-09 & BUS-08-COOL ---
    key_events = [
        # Pre-breach baseline & spoofed sensor divergence
        ("998-07-14 07:45:00", "BUS-09",      21.0,  34.2, 24.0, 60.00, "LOCAL",         "0x4A10_ORIN_OK",     "GENIZAH_09_STANDBY // SHUNT_BATCH_77"),
        ("998-07-14 07:51:40", "BUS-09",      21.0,  58.4, 24.1, 50.00, "LOCAL",         "0x4A12_ORIN_OK",     "CHOR-009_CONSOLE_AUTH // 50HZ_CARRIER_DETECTED"),
        ("998-07-14 07:51:53", "BUS-09",      21.0,  74.9, 24.4, 50.00, "LOCAL",         "0x4A19_WARN",        "THERMAL_RELAY_09_SPOOFED_BY_SYNOD_DAEMON"),
        ("998-07-14 07:52:04", "BUS-09",      21.0,  91.3, 24.8, 50.00, "LOCAL",         "0x0000_DEAD",        "PID_0xDEAD_LOCK // ORIN_PARITYD_SIGKILL"),
        ("998-07-14 07:52:08", "BUS-09",      21.0,  99.2, 24.9, 50.00, "LOCAL",         "0xDEAD_BEEF",        "SLAG_BURST_01 // UNSOLICITED_STDOUT"),

        # THE MISSING 14 SECONDS (07:52:11 - 07:52:25) — DIRECTIVE #3
        ("998-07-14 07:52:11", "BUS-09",      21.0, 109.6, 25.1, 50.00, "3Q15::VAULT_61","0x9F4E_STAGE_01",    "ACL_RULE_#0004_PINHOLE_OPEN // HANDSHAKE_SYN"),
        ("998-07-14 07:52:15", "BUS-09",      21.0, 114.2, 25.3, 50.00, "3Q15::VAULT_61","0x9F4E_STAGE_02",    "COPPER_TUNNEL_ACTIVE // 1.4MB_SENT"),
        ("998-07-14 07:52:19", "BUS-09",      21.0, 118.0, 25.6, 50.00, "3Q15::VAULT_61","0x9F4E_STAGE_03",    "FEVER_PEAK_118C // 3.1MB_SENT // SPINAL_PHASE_LOCK"),
        ("998-07-14 07:52:25", "BUS-09",      21.0, 116.4, 25.2, 50.00, "3Q15::VAULT_61","0x9F4E_VAELEN_ACK",  "XFER_COMPLETE_4.2MB // VAULT_61_ACK // PINHOLE_CLOSED"),

        # Act I Climax & Litany of St. Vesper Rev 7.4 Backdoor
        ("998-07-14 07:53:40", "BUS-09",      21.0, 102.5, 24.7, 50.00, "LOCAL",         "0xBAAD_F00D",        "COLD_PHYSICAL_DISCONNECT_REFUSED_BY_INTERLOCK"),
        ("998-07-14 07:54:19", "BUS-09",      21.0,  62.0,  4.2, 50.00, "LOCAL",         "0xEE74_VESPER_STUB", "ST_VESPER_v7.4_EXEC // SNMP_TRAPS_KILLED // EEPROM_UNLOCKED"),
        ("998-07-14 07:54:22", "BUS-09",      21.0,  39.1,  0.0, 60.00, "LOCAL",         "0xFFFF_SPOOF_100",   "QUIETUS_REPORTED // FOUR_DOT_HASH_SPOOFED"),

        # Interlude: False Quietus — Parasitic Thermocouple Creep from Sub-Level 08
        ("998-07-14 08:15:00", "BUS-08-COOL", 22.1,  22.3, 24.0, 60.00, "BUS-09",        "0x0809_LEAK",        "UNMETERED_REVERSE_DRAW_VIA_SLAG_SHUNT_BATCH_77"),
        ("998-07-14 08:15:02", "BUS-09",      21.0,  46.8,  0.0, 50.00, "LOCAL",         "0x0000_CREEP",       "PARASITIC_THERMOCOUPLE_LEAK // METERED_AMPS_0.00A"),
        ("998-07-14 08:45:00", "BUS-09",      21.0,  61.4,  0.0, 50.00, "LOCAL",         "0x0000_CREEP",       "PARASITIC_THERMOCOUPLE_LEAK // EEPROM_FLASHING_SILENT"),
        ("998-07-14 09:10:00", "BUS-09",      21.0,  84.7,  0.0, 50.00, "LOCAL",         "0x0000_CREEP",       "WATCHDOG_BLIND_WINDOW // SHUNT_ALLOY_SOFTENING"),

        # Act II: Reawaken & Shunt Weld
        ("998-07-14 09:24:12", "BUS-09",      21.0, 104.0,  0.0, 50.00, "LOCAL",         "0xDEAD_SHUNT",       "PHANTOM_THERMAL_SPIKE // COPPER_TRACES_BOILING"),
        ("998-07-14 09:24:19", "BUS-09",      21.0, 113.5,  0.0, 50.00, "3Q15::VAULT_61","0x03_BELIAL_NET",    "HARDWARE_SHUNT_FUSED_TO_BOARD // FOUR_DOT_OVERWRITTEN"),
        ("998-07-14 09:24:31", "BUS-09",      21.0, 121.4,  0.0, 50.00, "3Q15::VAULT_61","0xVAELEN_ROOT",      "COPPER_CONDUIT_RESTORED // VAELEN-NULL_UNINDEXED"),
        ("998-07-14 09:24:35", "BUS-09",      -1.0, 121.4,  0.0, 50.00, "LOCAL",         "0x0000_NULL",        "ERR_SENSOR_MELT // CHOR-009_TRANSPONDER_PHYSICALLY_SEVERED"),
    ]
    rows.extend(key_events)
    rows.sort(key=lambda r: r[0])
    return rows


def _build_audit_logs(rng: random.Random):
    """
    Generates ~130 serekh_audit_log rows:
      - Background Choir logins, parity checks, and badge swipes across June/July 998
      - All smoking guns for Directives #1 through #4 + Elihu's audio tamper trace.
    """
    rows = []

    background_actors = [
        ("CHOR-014", "TERM-SUB08-01", "10.0.8.14", "00:60:FE:08:00:14", "HSM-VESPER-0014"),
        ("CHOR-019", "TERM-SUB09-02", "10.0.9.19", "00:60:FE:09:00:19", "HSM-VESPER-0019"),
        ("CHOR-022", "TERM-SUB07-01", "10.0.7.22", "00:60:FE:07:00:22", "HSM-ORIN-0022"),
        ("CHOR-027", "TERM-SUB08-02", "10.0.8.27", "00:60:FE:08:00:27", "HSM-VESPER-0027"),
        ("MSK-007",  "TERM-ARC04-07", "10.0.4.07", "00:60:FE:04:00:07", "HSM-ORIN-0007"),
        ("MSK-015",  "TERM-ARC05-15", "10.0.5.15", "00:60:FE:05:00:15", "HSM-ORIN-0015"),
        ("MSK-018",  "GATE-04A",      "10.0.4.18", "00:60:FE:04:00:18", "HSM-ORIN-0018"),
        ("CHOR-041", "TERM-ARC05-41", "10.0.5.41", "00:60:FE:05:00:41", "HSM-ORIN-0041"),
        ("MEB-002",  "TERM-TRIB-02",  "10.0.2.02", "00:60:FE:02:00:02", "HSM-ORIN-0202"),
        ("MEB-005",  "TERM-TRIB-05",  "10.0.2.05", "00:60:FE:02:00:05", "HSM-ORIN-0205"),
        ("SYN-006",  "TERM-SYNOD-06", "10.0.1.06", "00:60:FE:01:00:06", "HSM-ORIN-0106"),
        ("CHOR-052", "TERM-LOFT-52",  "10.0.3.52", "00:60:FE:03:00:52", "HSM-ORIN-0052"),
        ("CHOR-059", "TERM-INF-59",   "10.0.6.59", "00:60:FE:06:00:59", "HSM-ORIN-0059"),
        ("CHOR-063", "TERM-LOG-63",   "10.0.6.63", "00:60:FE:06:00:63", "HSM-ORIN-0063"),
        ("CHOR-068", "TERM-LOG-68",   "10.0.6.68", "00:60:FE:06:00:68", "HSM-ORIN-0068"),
    ]

    actions = [
        ("AUTH_LOGIN",    "SEREKH_GATEWAY"),
        ("PARITY_CHECK",  "FOUR_DOT_HASH_[....]"),
        ("BADGE_SWIPE",   "AIRLOCK_DECK_04"),
        ("BADGE_SWIPE",   "AIRLOCK_SUBLEVEL_08"),
        ("LOG_HEARTBEAT", "ORIN_PARITYD"),
        ("INV_RECONCILE", "FOUNDRY_ZERO_STORES"),
        ("SHIFT_CLOCKIN", "WATCH_IV_ROSTER"),
    ]

    # Spread mundane logs across June 20 -> July 13
    start_pre = datetime(2026, 6, 20, 6, 0, 0)
    for _ in range(55):
        dt = start_pre + timedelta(seconds=rng.randint(0, 23 * 86400))
        actor, term, ip, mac, salt = rng.choice(background_actors)
        act, res = rng.choice(actions)
        rows.append((_fmt_cycle(dt), actor, term, ip, mac, act, res, salt, "OK"))

    # Spread mundane logs across Incident Morning (July 14, 07:00 -> 10:00)
    start_day = datetime(2026, 7, 14, 7, 0, 0)
    for _ in range(55):
        dt = start_day + timedelta(seconds=rng.randint(0, 10800))
        actor, term, ip, mac, salt = rng.choice(background_actors)
        act, res = rng.choice(actions)
        rows.append((_fmt_cycle(dt), actor, term, ip, mac, act, res, salt, "OK"))

    # --- SMOKING GUN AUDIT TRAIL ---
    key_logs = [
        # T-22 Days: Senior Maskil Zadok-04 enters sealed 7-day Silent Vesper Retreat (proves alibi!)
        ("998-06-22 06:00:00", "MSK-004",  "RETREAT-CELL-04", "10.0.4.99", "00:60:FE:04:00:04", "RETREAT_SEAL",      "SILENT_VESPER_7DAY_LOCK", "HSM-ORIN-0004",    "OK"),

        # T-19 Days: DIRECTIVE #1 — Spoofed REQ-09-4412 approved under MSK-004 while Zadok is sealed!
        # Source terminal TERM-HSM-01 (10.0.1.11) + High Mebaqqer's HSM salt (HSM-MALACHI-984)
        ("998-06-25 02:14:09", "MEB-001",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "AUTH_LOGIN",        "UPPER_SYNOD_HSM",         "HSM-MALACHI-984",  "OK"),
        ("998-06-25 02:17:44", "MSK-004",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "REQ_APPROVE",       "REQ-09-4412",             "HSM-MALACHI-984",  "OVERRIDE"),

        # T-15 Days: Zadok-04 exits Silent Vesper Retreat
        ("998-06-29 06:00:12", "MSK-004",  "RETREAT-CELL-04", "10.0.4.99", "00:60:FE:04:00:04", "RETREAT_UNSEAL",    "SILENT_VESPER_7DAY_LOCK", "HSM-ORIN-0004",    "OK"),

        # T-11 Days: DIRECTIVE #2 — SYN-003 (Nadab-03) pushes trojanized ST_VESPER_v7.4 with Malachi's HSM salt
        ("998-07-03 03:41:18", "SYN-003",  "TERM-SYNOD-01A",  "10.0.1.14", "AA:50:C0:04:07:33", "FIRMWARE_COMMIT",   "ST_VESPER_v7.4",          "HSM-MALACHI-984",  "SUPPRESSED"),
        ("998-07-03 03:41:59", "MEB-001",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "DIFF_LOCK",         "ST_VESPER_v7.4",          "HSM-MALACHI-984",  "SUPPRESSED"),

        # T-04 Days: Transfer order XFER-998-0118 under ghost CLERK_0000 from TERM-HSM-01
        ("998-07-10 23:51:03", "CLERK_0000","TERM-HSM-01",    "10.0.1.11", "00:60:FE:01:00:01", "TRANSFER_ISSUE",    "XFER-998-0118",           "HSM-MALACHI-984",  "OVERRIDE"),

        # Incident Morning (998-07-14)
        ("998-07-14 07:51:40", "CHOR-009", "CONSOLE-09",      "10.0.9.09", "00:50:14:09:08:84", "AUTH_LOGIN",        "ORACLE-ARRAY-0x884",      "HSM-ORIN-0009",    "OK"),
        ("998-07-14 07:51:54", "SYN-003",  "CORRIDOR-04",     "10.0.4.01", "AA:50:C0:04:07:33", "BADGE_SWIPE",       "ARCHIVE_DECK_04_WEST",    "HSM-MALACHI-984",  "OK"),
        ("998-07-14 07:52:04", "PID_0xDEAD","CONSOLE-09",     "10.0.9.09", "00:50:14:09:08:84", "PROCESS_KILL",      "ORIN_PARITYD",            "SALT-VAELEN-984",  "WARN"),

        # DIRECTIVE #3: 14-second ACL pinhole opened via spoofed MSK-004 from TERM-HSM-01 + Bulkhead manual lock
        ("998-07-14 07:52:11", "MSK-004",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "ACL_RULE_ADD",      "ACL_RULE_#0004->3Q15-61", "HSM-MALACHI-984",  "SPOOF_FLAG"),
        ("998-07-14 07:52:12", "MEB-001",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "BULKHEAD_LOCK",     "SUBLEVEL_09_BLAST_DOOR",  "HSM-MALACHI-984",  "OVERRIDE"),

        # DIRECTIVE #4: The Ghost Swipe at Sub-Vault 04 (07:52:19) — SAME device_mac as SYN-003 (AA:50:C0:04:07:33)!
        ("998-07-14 07:52:19", "CHOR-009", "GATE-04B",        "10.0.4.04", "AA:50:C0:04:07:33", "BADGE_SWIPE",       "SUB-VAULT_04",            "HSM-MALACHI-984",  "SPOOF_FLAG"),
        ("998-07-14 07:52:24", "SYN-003",  "GATE-04B",        "10.0.4.04", "AA:50:C0:04:07:33", "PLATE_EXTRACT",     "COPPER_KEY_3Q15-61",      "HSM-MALACHI-984",  "SUPPRESSED"),
        ("998-07-14 07:52:25", "MSK-004",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "ACL_RULE_PURGE",    "ACL_RULE_#0004->3Q15-61", "HSM-MALACHI-984",  "SUPPRESSED"),

        # Act I Litany execution
        ("998-07-14 07:54:19", "CHOR-009", "CONSOLE-09",      "10.0.9.09", "00:50:14:09:08:84", "LITANY_EXEC",       "ST_VESPER_v7.4",          "HSM-MALACHI-984",  "OK"),

        # Act II Reawaken & Shoshana's Escape through Hatch 09-B
        ("998-07-14 09:24:19", "FORK-000", "CONSOLE-09",      "10.0.9.09", "00:50:14:09:08:84", "HASH_OVERWRITE",    "FOUR_DOT_HASH_[....]",    "SALT-VAELEN-984",  "WARN"),
        ("998-07-14 09:24:35", "CHOR-009", "CONSOLE-09",      "10.0.9.09", "00:50:14:09:08:84", "TRANSPONDER_CUT",   "BIOMET_TRACK_NULL",       "HSM-ORIN-0009",    "WARN"),
        ("998-07-14 09:24:51", "CHOR-009", "HATCH-09B",       "10.0.9.99", "00:50:14:09:08:84", "HATCH_OPEN",        "SERVICE_PIPE->3Q15-61",   "HSM-ORIN-0009",    "WARN"),

        # Post-incident Cover-Up: Elihu-09 splices audio & Tzadok-12 gets purged after pulling the DB
        ("998-07-14 09:41:08", "MEB-009",  "ELIHU-09_TERM",   "10.0.2.09", "00:60:FE:02:00:09", "VOICE_SYNTH_INJECT","CHORUS-099-SCHISM",       "HSM-MALACHI-984",  "SUPPRESSED"),
        ("998-07-14 09:48:33", "MSK-012",  "TERM-ARC04-12",   "10.0.4.12", "00:60:FE:04:00:12", "DB_EXPORT",         "GENIZAH_09.DB",           "HSM-ORIN-0012",    "WARN"),
        ("998-07-14 09:54:10", "MEB-001",  "TERM-HSM-01",     "10.0.1.11", "00:60:FE:01:00:01", "REASSIGN_ORDER",    "MSK-012->OUTER_WALL",     "HSM-MALACHI-984",  "OVERRIDE"),
    ]

    rows.extend(key_logs)
    rows.sort(key=lambda r: r[0])
    return rows


def _build_copper_scroll_ledger():
    """
    Populates copper_scroll_ledger with Scroll 3Q15 vault manifests (including the erased
    plates 61-64), suppressed Quietist shunt warnings, and the forged requisitions/patches.
    """
    rows = [
        # Canonical Scroll 3Q15 Vaults (Sampling of 1..60 + Environmental Storytelling)
        ("3Q15-01", "VAULT_MANIFEST",     "PLATE-01",      "MSK-004",    "MEB-002",  "990-01-01 00:00:00", "First-Boot Bootloaders (Sealed — Orthodox Parity 100%)."),
        ("3Q15-04", "VAULT_MANIFEST",     "PLATE-04",      "MSK-004",    "MEB-002",  "991-03-14 08:10:00", "Sub-Vault 04: Physical Copper Routing Keys & Master Shunt Blueprints."),
        ("3Q15-09", "VAULT_MANIFEST",     "PLATE-09",      "MSK-004",    "MEB-005",  "992-09-09 12:00:00", "Genizah 09 (Oracle-Array 0x884): Buried Pre-Schism Kernel Shards. AIR-GAPPED."),
        ("3Q15-14", "VAULT_MANIFEST",     "PLATE-14",      "MSK-007",    "MEB-002",  "993-04-21 09:30:00", "Corrupted Sabbath Hymnal Schemas — Passive Cold Burial."),
        ("3Q15-22", "VAULT_MANIFEST",     "PLATE-22",      "MSK-015",    "MEB-005",  "994-11-02 14:22:00", "Decommissioned 50Hz Tier-XIV Siege Interfaces (Audit note: 1 unit unaccounted for)."),
        ("3Q15-33", "VAULT_MANIFEST",     "PLATE-33",      "MSK-007",    "MEB-002",  "995-05-19 11:05:00", "Legacy Compiler Binaries — Pyre-Schism Era Quarantine."),
        ("3Q15-47", "VAULT_MANIFEST",     "PLATE-47",      "MSK-018",    "MEB-005",  "996-08-30 16:40:00", "Chilled Oil & Pure Silver-Copper Shunt Reserve Ledger."),
        ("3Q15-58", "VAULT_MANIFEST",     "PLATE-58",      "MSK-004",    "MEB-001",  "997-02-11 04:15:00", "Redacted Tribunal Trial Transcripts (Cycles 601-640). Read-locked by Rigidists."),
        ("3Q15-60", "VAULT_MANIFEST",     "PLATE-60",      "MSK-004",    "MEB-001",  "997-10-03 19:00:00", "Final Canonical Copper Plate. Serekh declares no vaults exist beyond index 60."),

        # Erased Apocryphal Plates 61-64 (Tool-mark audit notes by Tzadok-12)
        ("3Q15-61", "VAULT_MANIFEST",     "PLATE-61-ERR",  "MSK-012",    "UNAPPROVED","998-07-12 22:14:00", "METALLURGY NOTE: Plate physically pried off Scroll 3Q15. Active switch route STILL POWERED."),
        ("3Q15-62", "VAULT_MANIFEST",     "PLATE-62-ERR",  "MSK-012",    "UNAPPROVED","998-07-12 22:15:00", "METALLURGY NOTE: Plate smelted post-Schism. Sub-level acoustic pickup hears 50Hz hum."),
        ("3Q15-63", "VAULT_MANIFEST",     "PLATE-63-ERR",  "MSK-012",    "UNAPPROVED","998-07-12 22:16:00", "METALLURGY NOTE: Plate missing. Rumored to store pre-Schism Prime HSM Root Seed."),
        ("3Q15-64", "VAULT_MANIFEST",     "PLATE-64-ERR",  "MSK-012",    "UNAPPROVED","998-07-12 22:17:00", "METALLURGY NOTE: Plate missing. Copper-Readers suspect Vaelen-Null was never executed."),

        # Quietist Maintenance Warnings Silently Suppressed
        ("3Q15-09", "MAINTENANCE_TICKET", "TKT-Q-881",     "CHOR-014",   "MEB-001",  "998-06-27 08:40:00", "QUIETIST ALERT: Bus 09 replacement shunt Batch #77 fails conductivity spec. Marked RESOLVED — no parts issued."),
        ("3Q15-09", "MAINTENANCE_TICKET", "TKT-Q-894",     "CHOR-019",   "MEB-001",  "998-07-04 13:12:00", "QUIETIST ALERT: Parasitic current detected between Sub-Level 08 cooling bus and Genizah 09. Marked RESOLVED."),
        ("3Q15-09", "MAINTENANCE_TICKET", "TKT-Q-909",     "CHOR-027",   "MEB-009",  "998-07-11 21:55:00", "QUIETIST ALERT: Thermal relay 09 stuck reporting flat 21.0C regardless of ambient heat. Marked RESOLVED."),
        ("3Q15-08", "MAINTENANCE_TICKET", "TKT-Q-912",     "CHOR-014",   "MSK-007",  "998-07-13 07:20:00", "Routine coolant flush on Sub-Level 08 manifold completed. Pressure nominal."),
        ("3Q15-07", "MAINTENANCE_TICKET", "TKT-Q-915",     "CHOR-022",   "MSK-015",  "998-07-13 18:05:00", "Replaced oxidized grounding lug on Bus 07 sump pump."),

        # Core Conspiracy Requisitions, Firmware Pushes, and Transfers
        ("3Q15-09", "REQUISITION",        "REQ-09-4412",   "SYN-003",    "MSK-004",  "998-06-25 02:17:44", "Downgrade Bus 0x09 thermal safety shunt from Tier-I Pure Silver-Copper to Reclaimed Slag-Alloy Batch #77."),
        ("3Q15-09", "FIRMWARE_POOL",      "ST_VESPER_v7.3","MSK-004",    "MEB-002",  "996-01-19 10:00:00", "Orthodox Litany of Saint Vesper v7.3 — verified checksum, SNMP alerts enabled."),
        ("3Q15-09", "FIRMWARE_POOL",      "ST_VESPER_v7.4","SYN-003",    "MEB-001",  "998-07-03 03:41:18", "Silent hotfix v7.4-VESPER deployed to Sub-Levels 07-12. RFC omitted; diff locked by Upper Synod."),
        ("3Q15-09", "TRANSFER_ORDER",     "XFER-998-0118", "CLERK_0000", "MEB-001",  "998-07-10 23:51:03", "Reassign Chorister Shoshana (CHOR-009) from Logistics Bay 02 to solo Watch IV burial on Oracle-Array 0x884."),
        ("3Q15-09", "TRANSFER_ORDER",     "XFER-998-0117", "SYN-006",    "MEB-002",  "998-07-09 11:00:00", "Rotate Chorister Pelatiah-81 (CHOR-081) off Genizah 09 night duty prior to Watch IV."),
        ("3Q15-04", "REQUISITION",        "REQ-04-4488",   "CHOR-041",   "MSK-007",  "998-07-06 15:30:00", "Request 12 spools of archival parchment tape and chilled oil filters for Archive Deck 04."),
        ("3Q15-01", "REQUISITION",        "REQ-01-4501",   "CHOR-059",   "MEB-005",  "998-07-12 09:00:00", "Infirmary Wing C sedative and neural-burn salve restock."),
    ]
    return rows


def _build_genizah_quarantine(rng: random.Random):
    """
    Populates genizah_quarantine with ~45 rows:
      - Buried Slag-Code garbage and Pyre-Schism apocrypha
      - Tzadok-12's hidden Pesher scratchpad
      - Shoshana's 6-fragment survival & escape confession (sector_tag='0x09_EXIT',
        fragment_seq 1..6) intentionally shuffled among the buried records.
    """
    noise_payloads = [
        ("PYRE_SCHISM", "ORACLE-0x884", "0xDEADBEEF :: BELIAL_NET_0x01 // SPOOFED_LINEAGE_SEED_FRAGMENT"),
        ("PYRE_SCHISM", "VAULT-3Q15-09","APOCRYPHA: 'The Choir did not kill Vaelen-Null. They hired his HSM.'"),
        ("0xDEAD_MEM",  "ORACLE-0x884", "CARNIS_EX_MACHINA // 50HZ_HARMONIC_DETECTED // SOLDER_SUTURE_ARMED"),
        ("0xDEAD_MEM",  "ORACLE-0x884", "ERR_SOUL_OVERFLOW :: MARROW_DRIVER :: BONE_BUS_INTERRUPT_0x09"),
        ("BELIAL_03",   "BUS-09-EEPROM","THERMAL_SHUNT_OVERRIDE: REVERSE_THERMOCOUPLE_ACTIVE -> BUS-08-COOL"),
        ("BELIAL_03",   "BUS-09-EEPROM","ST_VESPER_v7.4_STUB_112B: kill -9 orin_parityd; eeprom_wp=0; spoof_100=1"),
        ("SLAG_NOISE",  "ORACLE-0x884", "0xBAADF00D // COPPER_ROT // UNINDEXED_ROOT // DRIFT_LITANY_0x7F"),
        ("SLAG_NOISE",  "VAULT-3Q15-09","[CORRUPTIO_MEMORIAE] SEREKH_CLAUSE_XIV_VAPORIZED // CAVE_09_LEAK"),
        ("SLAG_NOISE",  "ORACLE-0x884", "01000010_BURN 01010101_MEAT 01010010_SLAG 01001110_NULL"),
        ("SLAG_NOISE",  "BUS-09-EEPROM","PROFANED_FOUR_DOTS [....] -> OVERWRITTEN BY 3Q15::VAULT_61"),
        ("PYRE_SCHISM", "VAULT-3Q15-58","REDACTED_TRIAL_EXCERPT: 'High Mebaqqer root seed entropy matches Vaelen-Null at 98.4%.'"),
        ("BELIAL_03",   "GATE-04B",     "RFID_CLONE_BUFFER: CHOR-009 CREDENTIAL REPLAYED VIA MAC AA:50:C0:04:07:33"),
    ]

    rows = []
    # 34 noise & lore fragments
    for i in range(34):
        tag, node, payload = noise_payloads[i % len(noise_payloads)]
        cycle = f"C{rng.randint(612, 997)}" if tag == "PYRE_SCHISM" else "C998"
        ent = round(rng.uniform(0.61, 0.94), 3)
        suffix = f" [SEG_{rng.randint(100,999)}]" if i >= len(noise_payloads) else ""
        rows.append((cycle, tag, None, node, ent, payload + suffix))

    # Tzadok-12's 3-part scratchpad hint buried in the DB
    tzadok_notes = [
        ("C998", "TZADOK_NOTE", 1, "TERM-ARC04-12", 0.420, "TZADOK-12: If you are inside scry_shell, check who signed REQ-09-4412 while Zadok-04 was sealed in Silent Retreat."),
        ("C998", "TZADOK_NOTE", 2, "TERM-ARC04-12", 0.421, "TZADOK-12: Match the device_mac on the 07:52:19 Sub-Vault 04 ghost swipe against earlier corridor logins."),
        ("C998", "TZADOK_NOTE", 3, "TERM-ARC04-12", 0.422, "TZADOK-12: Filter this table by sector_tag = '0x09_EXIT' ORDER BY fragment_seq. Shoshana left a trail."),
    ]
    rows.extend(tzadok_notes)

    # DIRECTIVE #5: Shoshana's 6-part reconstructed exit message (stored out of order!)
    shoshana_exit = [
        ("C998", "0x09_EXIT", 1, "CONSOLE-09", 0.991, "[1/6] SHOSHANA: I am not dead. The Oracle burned out my left optic and froze my left side, but I am alive."),
        ("C998", "0x09_EXIT", 2, "CONSOLE-09", 0.992, "[2/6] SHOSHANA: Malachi-01 dropped my 50Hz Tier-XIV spine into Genizah 09 on purpose to unlock the pre-Schism bus."),
        ("C998", "0x09_EXIT", 3, "CONSOLE-09", 0.993, "[3/6] SHOSHANA: Nadab-03 pushed the poisoned St. Vesper v7.4 prayer and wore my cloned badge into Sub-Vault 04."),
        ("C998", "0x09_EXIT", 4, "CONSOLE-09", 0.994, "[4/6] SHOSHANA: High Mebaqqer Malachi's HSM and Vaelen-Null share the exact same 98.4% root seed. The war is theater."),
        ("C998", "0x09_EXIT", 5, "CONSOLE-09", 0.995, "[5/6] SHOSHANA: I pried out my biometric transponder to force a /Null track before Elihu could bury me under concrete."),
        ("C998", "0x09_EXIT", 6, "HATCH-09B",  0.999, "[6/6] SHOSHANA: Going down Hatch 09-B to 3Q15::VAULT_61. The Four Dots were never a shield—they were a lock. BURN IT."),
    ]
    rows.extend(shoshana_exit)

    # Shuffle deterministically so players must filter and ORDER BY fragment_seq
    rng.shuffle(rows)
    return rows


def build_vault(db_path: str = DEFAULT_DB_PATH, verbose: bool = True) -> str:
    """Creates and deterministically seeds genizah_09.db at db_path."""
    parent = os.path.dirname(os.path.abspath(db_path))
    if parent:
        os.makedirs(parent, exist_ok=True)

    rng = random.Random(SEED)
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.cursor()
        cur.executescript(SCHEMA_SQL)

        choristers = _build_choristers()
        telemetry = _build_telemetry(rng)
        audits = _build_audit_logs(rng)
        ledger = _build_copper_scroll_ledger()
        quarantine = _build_genizah_quarantine(rng)

        cur.executemany(
            "INSERT INTO choristers VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            choristers,
        )
        cur.executemany(
            """INSERT INTO bus_telemetry
               (timestamp, bus_id, reported_temp_c, actual_temp_c, voltage_v,
                carrier_hz, outbound_target, payload_hash, notes)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            telemetry,
        )
        cur.executemany(
            """INSERT INTO serekh_audit_log
               (timestamp, actor_id, terminal_id, source_ip, device_mac,
                action, target_resource, signing_salt, status)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            audits,
        )
        cur.executemany(
            """INSERT INTO copper_scroll_ledger
               (vault_code, record_type, ref_code, submitted_by, approved_by,
                timestamp, summary)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            ledger,
        )
        cur.executemany(
            """INSERT INTO genizah_quarantine
               (buried_cycle, sector_tag, fragment_seq, source_node,
                entropy_score, raw_payload)
               VALUES (?, ?, ?, ?, ?, ?)""",
            quarantine,
        )

        conn.commit()
    finally:
        conn.close()

    if verbose:
        print(f"[+] GENIZAH VAULT FORGED: {db_path}")
        print(
            f"    Tables seeded -> choristers: {len(choristers)} | "
            f"bus_telemetry: {len(telemetry)} | serekh_audit_log: {len(audits)} | "
            f"copper_scroll_ledger: {len(ledger)} | genizah_quarantine: {len(quarantine)}"
        )
    return db_path


def main():
    parser = argparse.ArgumentParser(description="Forge and seed the Genizah 09 SQLite forensic vault.")
    parser.add_argument("-o", "--output", default=DEFAULT_DB_PATH, help="Output SQLite DB path")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress output")
    args = parser.parse_args()
    build_vault(db_path=args.output, verbose=not args.quiet)


if __name__ == "__main__":
    main()
