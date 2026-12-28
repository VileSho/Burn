import os
import sys
import time
import shutil
import sqlite3
import textwrap
import argparse

# Enable ANSI escape sequences on Windows terminals (.exe compatibility)
if os.name == "nt":
    os.system("")

# Ensure sibling modules (make_vault, shema_tap) resolve cleanly in dev & packaged builds
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

try:
    import make_vault
except ImportError:
    make_vault = None

try:
    import shema_tap
except ImportError:
    shema_tap = None

# ANSI Color Palette (matched across first_contact.py, reawaken.py, shema_tap.py)
AMBER = "\033[38;5;214m"
GOLD = "\033[38;5;220m"
CYAN = "\033[38;5;45m"
GREEN = "\033[38;5;78m"
WHITE_BOLD = "\033[1;37m"
RED = "\033[38;5;196m"
CRIMSON = "\033[38;5;160m"
DARK_RED = "\033[38;5;88m"
DIM = "\033[2m"
INVERT = "\033[7m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

TABLE_DESCRIPTIONS = {
    "choristers": "Iron Choir personnel roster, factions, augmetic Hz, and status.",
    "bus_telemetry": "Bus 01-09 sensor logs, actual vs reported temps, and outbound traffic.",
    "serekh_audit_log": "Logins, badge swipes, ACL edits, device MACs, and HSM signing salts.",
    "copper_scroll_ledger": "Scroll 3Q15 vault plates, Quietist tickets, requisitions, and patches.",
    "genizah_quarantine": "Buried Slag-Code shards, apocrypha, and fragmented exit logs.",
}

DIRECTIVES = [
    {
        "id": 1,
        "title": "The Spoofed Requisition (REQ-09-4412)",
        "question": "Who forged Zadok-04's approval on REQ-09-4412? Enter the true source terminal ID, IP, or actor ID:",
        "accepted": {
            "term-hsm-01", "10.0.1.11", "meb-001", "malachi-01",
            "malachi", "hsm-malachi-984",
        },
        "confirmed": "CONFIRMED: Approved from TERM-HSM-01 (10.0.1.11) using High Mebaqqer Malachi-01's salt (HSM-MALACHI-984) while Zadok-04 was sealed in Silent Retreat.",
        "hint": "Check serekh_audit_log for target_resource = 'REQ-09-4412' and compare its terminal_id / source_ip against earlier AUTH_LOGIN rows and MSK-004's RETREAT_SEAL dates.",
    },
    {
        "id": 2,
        "title": "The Poisoned Prayer (ST_VESPER_v7.4)",
        "question": "Which account committed the trojanized ST_VESPER_v7.4 firmware to the Sub-Level 09 pool?",
        "accepted": {"syn-003", "nadab-03", "nadab"},
        "confirmed": "CONFIRMED: Synod Scribe Nadab-03 (SYN-003) pushed ST_VESPER_v7.4 under HSM-MALACHI-984 while Malachi-01 locked the diff.",
        "hint": "Search copper_scroll_ledger or serekh_audit_log WHERE target_resource LIKE '%VESPER%' (or ref_code LIKE '%VESPER%'), then JOIN against choristers.",
    },
    {
        "id": 3,
        "title": "The Missing 14 Seconds (07:52:11 - 07:52:25)",
        "question": "What final payload hash was acknowledged by 3Q15::VAULT_61 during the 14-second tunnel?",
        "accepted": {"0x9f4e_vaelen_ack", "9f4e_vaelen_ack", "0x9f4e"},
        "confirmed": "CONFIRMED: 4.2 MB routed from BUS-09 to 3Q15::VAULT_61 closed with payload hash 0x9F4E_VAELEN_ACK.",
        "hint": "Query bus_telemetry WHERE bus_id = 'BUS-09' AND outbound_target != 'LOCAL' (or filter timestamps between '998-07-14 07:52:11' and '998-07-14 07:52:25').",
    },
    {
        "id": 4,
        "title": "The Ghost Swipe (Sub-Vault 04 @ 07:52:19)",
        "question": "Who actually used Shoshana's cloned badge at Sub-Vault 04? Enter their Chorister ID, name, or device MAC:",
        "accepted": {"syn-003", "nadab-03", "nadab", "aa:50:c0:04:07:33"},
        "confirmed": "CONFIRMED: Device MAC AA:50:C0:04:07:33 belongs to Nadab-03 (SYN-003), who swiped into Sub-Vault 04 as CHOR-009 to extract COPPER_KEY_3Q15-61.",
        "hint": "Find the 07:52:19 BADGE_SWIPE at SUB-VAULT_04 in serekh_audit_log, grab its device_mac, then query every row sharing that exact device_mac.",
    },
    {
        "id": 5,
        "title": "The Fate of Subject 09 (Genizah Quarantine)",
        "question": "Reconstruct Shoshana's 0x09_EXIT fragments: through which hatch did she escape, or to which vault is she heading?",
        "accepted": {
            "hatch-09b", "hatch 09-b", "hatch 09b", "09-b", "09b",
            "3q15::vault_61", "3q15-61", "vault_61", "vault 61", "plate 61",
        },
        "confirmed": "CONFIRMED: Shoshana survived, ripped her biometric transponder to /Null, and descended HATCH-09B toward 3Q15::VAULT_61.",
        "hint": "Run: SELECT fragment_seq, raw_payload FROM genizah_quarantine WHERE sector_tag = '0x09_EXIT' ORDER BY fragment_seq;",
    },
]

FALLBACK_INTERCEPT = """====================================================================
CHORUS INTERCEPT ID: CHORUS-099-SCHISM // MEBAQQER AUDIT STACK
TARGET SIGNAL: Chorister Shoshana [CHOR-234072348025234ii2342355]
LOCUS: The Grand Architecture // Sub-Level 09 (Genizah 09)
TIMESTAMP: Cycle 998, Watch IV // [OFFICIAL TRIBUNAL TRANSCRIPT]
RAW_CAPTURE_REF: 0x099_UNFILTERED // 3-CH SHEMA-TAP [SEALED]
====================================================================

[00:01:02] [SHOSHANA]: Overseer? I'm running the Seventh Verse burial
routine on Genizah 09. St. Orin's parity check is ticking along, but
Console 09 is drawing heavy current. The chassis is hot.

[00:01:15] [OVERSEER-AUTO]: Diagnostic: Sub-Level 09 baseline registers
nominal at 21.0°C. Please recalibrate your Ferrum thermal sensors,
Chorister.

[00:01:28] [SHOSHANA]: I'm not misreading the telemetry. The copper
leads are humming. It sounds like... clicking. Like old teeth. There's
an unindexed process locking the Genizah under PID 0xDEAD. Executing
Litany of Force now.

[00:01:42] [OVERSEER-AUTO]: Warning: Override protocol 'Litany of Force'
requires manual counter-signature from a Senior Maskil.

[00:01:42 - 00:02:05] [23.0s LOW-SIGNAL SILENCE TRIMMED BY MEBAQQER-AUTO v4.2]

[00:02:05] [OVERSEER-AUTO]: Error: Audio parsing failure. Your internal
chorus-coder reports voltage variance. Heart rate exceeds 140 BPM.
Remain stationary while an Infirmary unit is dispatched to Sub-Level 09.

[00:02:18] [SHOSHANA]: I reject the Four Dots. The Copper Scroll is
open and Vaelen-Null speaks true. Sever the link—SEVER THE LINK—

[00:02:30] [OVERSEER-AUTO]: Alert: Catastrophic Slag-Code bleed inside
Sub-Level 09. Vault bulkheads sealed per Serekh containment protocol.
Biometrics for Chorister Shoshana dropped below life-sign threshold.

[00:02:41] [SIGNAL LOST // SUBJECT TERMINATED]
[00:02:42] [RESIDUAL STRING]: t_h_e_c_h_o_i_r_i_s_a_t_o_m_b
====================================================================
[TIP: Notice the 23s gap and RAW_CAPTURE_REF? Type 'shema' to pull 0x099_UNFILTERED.]"""


def term_width():
    return max(72, min(124, shutil.get_terminal_size((100, 24)).columns))


def typewriter(text, speed=0.022, color=AMBER):
    sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write(RESET + "\n")


def get_writable_db_path(explicit_path=None):
    """
    Resolves a writable path for genizah_09.db:
      - Explicit CLI path if provided
      - Local db_forensics/genizah_09.db during repo development
      - OS user data directory (~/.local/share/burn or %APPDATA%\\Burn) when packaged
    """
    if explicit_path:
        return explicit_path

    is_frozen = getattr(sys, "frozen", False)
    local_candidate = os.path.join("db_forensics", "genizah_09.db")

    if not is_frozen and os.access(os.getcwd(), os.W_OK):
        return local_candidate

    if os.name == "nt":
        base = os.environ.get("APPDATA", os.path.expanduser("~"))
        return os.path.join(base, "Burn", "genizah_09.db")

    xdg = os.environ.get("XDG_DATA_HOME", os.path.join(os.path.expanduser("~"), ".local", "share"))
    return os.path.join(xdg, "burn", "genizah_09.db")


def ensure_vault(db_path, force_rebuild=False):
    if force_rebuild or not os.path.exists(db_path):
        if make_vault is None:
            print(f"{RED}[ERR] Vault missing at '{db_path}' and make_vault.py could not be imported.{RESET}")
            sys.exit(1)
        make_vault.build_vault(db_path=db_path, verbose=True)


def print_table(headers, rows, max_rows=35):
    """Aligned ASCII table with smart per-cell wrapping so wide logs never break layout."""
    if not rows:
        print(f"{AMBER}[!] Pesher returned 0 rows.{RESET}\n")
        return

    total = len(rows)
    shown = rows[:max_rows] if max_rows else rows
    str_rows = [[("NULL" if v is None else str(v)) for v in row] for row in shown]

    num_cols = len(headers)
    natural = [len(h) for h in headers]
    for r in str_rows:
        for i, val in enumerate(r):
            natural[i] = max(natural[i], len(val))

    # Budget total width cleanly to terminal width
    avail = term_width() - (3 * num_cols + 1)
    widths = list(natural)
    while sum(widths) > avail and max(widths) > 10:
        widest = widths.index(max(widths))
        widths[widest] = max(10, widths[widest] - 1)

    divider = f"{DIM}+" + "+".join("-" * (w + 2) for w in widths) + f"+{RESET}"
    hdr = (
        f"{DIM}|{RESET}"
        + f"{DIM}|{RESET}".join(
            f" {GOLD}{h[:widths[i]].ljust(widths[i])}{RESET} "
            for i, h in enumerate(headers)
        )
        + f"{DIM}|{RESET}"
    )

    print(divider)
    print(hdr)
    print(divider)

    for r in str_rows:
        wrapped_cols = [
            textwrap.wrap(val, width=widths[i], break_long_words=True, break_on_hyphens=False) or [""]
            for i, val in enumerate(r)
        ]
        line_count = max(len(c) for c in wrapped_cols)
        for ln in range(line_count):
            cells = []
            for i in range(num_cols):
                piece = wrapped_cols[i][ln] if ln < len(wrapped_cols[i]) else ""
                col_color = ""
                if any(k in r[i] for k in ("VAULT_61", "SPOOF_FLAG", "0x9F4E", "HSM-MALACHI", "0x09_EXIT", "BIOMET_NULL")):
                    col_color = RED
                elif any(k in r[i] for k in ("SUPPRESSED", "OVERRIDE", "WARN", "UNAPPROVED")):
                    col_color = AMBER
                cells.append(f" {col_color}{piece.ljust(widths[i])}{RESET} ")
            print(f"{DIM}|{RESET}" + f"{DIM}|{RESET}".join(cells) + f"{DIM}|{RESET}")
        if line_count > 1:
            print(divider)

    if max(len(textwrap.wrap(v, width=widths[i]) or [""]) for i, v in enumerate(str_rows[-1])) == 1:
        print(divider)

    if max_rows and total > max_rows:
        print(
            f"{AMBER}[+] Showing {max_rows} of {total} rows. "
            f"Narrow your Pesher with WHERE / LIMIT (or type 'limit off').{RESET}\n"
        )
    else:
        print(f"{GREEN}[+] {total} row(s) returned.{RESET}\n")


def show_banner(db_path):
    w = term_width()
    print(f"{AMBER}{'═' * w}{RESET}")
    print(f"{GOLD} THE IRON CHOIR // MEBAQQER PESHER TERMINAL  [GENIZAH_09.DB]{RESET}")
    print(f"{DIM} CASE REF: 0x992-Y7-ALTERED  |  FOUR-DOT HASH: [....]  |  DB: {db_path}{RESET}")
    print(f"{AMBER}{'═' * w}{RESET}")
    print(
        f" {WHITE_BOLD}CORE COMMANDS:{RESET}  "
        f"{CYAN}briefing{RESET}  {CYAN}tables{RESET}  {CYAN}schema{RESET}  "
        f"{CYAN}intercept{RESET}  {RED}shema{RESET}  {CYAN}hint [1-5]{RESET}  "
        f"{GOLD}indict{RESET}  {CYAN}help{RESET}  {DIM}exit{RESET}\n"
        f" {DIM}Enter any read-only SQL query (SELECT ...) to interrogate Genizah 09.{RESET}\n"
    )


def show_tables(cur):
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name;")
    tables = [row[0] for row in cur.fetchall()]
    rows = []
    for t in tables:
        cur.execute(f'SELECT COUNT(*) FROM "{t}";')
        count = cur.fetchone()[0]
        rows.append((t, count, TABLE_DESCRIPTIONS.get(t, "")))
    print_table(["table_name", "rows", "genizah_contents"], rows, max_rows=None)


def show_schema(cur, target=None):
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name;")
    tables = [row[0] for row in cur.fetchall()]
    if target:
        if target not in tables:
            print(f"{RED}[!] Unknown table '{target}'. Type 'tables' to list valid vaults.{RESET}\n")
            return
        tables = [target]

    for t in tables:
        cur.execute(f'PRAGMA table_info("{t}");')
        cols = [(r[1], r[2], "PK" if r[5] else "") for r in cur.fetchall()]
        print(f"{GOLD}TABLE: {t}{RESET}")
        print_table(["column", "type", "key"], cols, max_rows=None)


def show_briefing(solved):
    w = term_width()
    print(f"\n{GOLD}{'─' * w}{RESET}")
    print(f"{WHITE_BOLD} MANDATORY PESHER DIRECTIVES // CASE 0x992 ({len(solved)}/5 SOLVED){RESET}")
    print(f"{GOLD}{'─' * w}{RESET}")
    for d in DIRECTIVES:
        badge = f"{GREEN}[SOLVED]{RESET}" if d["id"] in solved else f"{RED}[ OPEN ]{RESET}"
        print(f"  {badge} {WHITE_BOLD}#{d['id']} — {d['title']}{RESET}")
        if d["id"] in solved:
            print(f"           {DIM}{d['confirmed']}{RESET}")
        else:
            print(f"           {AMBER}{d['question']}{RESET}")
    print(f"{GOLD}{'─' * w}{RESET}")
    if len(solved) == len(DIRECTIVES):
        print(f"{GREEN} All 5 directives verified! Type '{WHITE_BOLD}conclude{GREEN}' to deliver your final adjudication.{RESET}\n")
    else:
        print(f"{DIM} Type 'indict' to submit findings, 'hint <1-5>' for guidance, or 'shema' for raw 0x099 telemetry.{RESET}\n")


def show_intercept():
    candidates = [
        os.path.join(BASE_DIR, "chorus_intercept.txt"),
        os.path.join(os.getcwd(), "chorus_intercept.txt"),
    ]
    text = None
    for path in candidates:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                text = f.read()
            break
    print(f"\n{CYAN}{text if text else FALLBACK_INTERCEPT}{RESET}\n")


def show_help():
    print(f"""
{GOLD}PESHER SHELL COMMANDS:{RESET}
  {WHITE_BOLD}briefing{RESET} (or {WHITE_BOLD}tickets{RESET})   View the 5 Mandatory Pesher Directives & progress
  {WHITE_BOLD}tables{RESET}                  List all Genizah tables with row counts
  {WHITE_BOLD}schema [table]{RESET}          Inspect column names and data types
  {WHITE_BOLD}intercept{RESET}               Read the official Tribunal transcript (chorus_intercept.txt)
  {RED}shema{RESET}                   Mount raw 3-channel Braindance capture (0x099_UNFILTERED)
  {WHITE_BOLD}hint [1-5]{RESET}              Get a non-spoiler SQL nudge for directive 1..5
  {GOLD}indict [1-5]{RESET}            Submit evidence for one or all open directives
  {GREEN}conclude{RESET}                Trigger final adjudication once all 5 directives are solved
  {WHITE_BOLD}limit [N|off]{RESET}           Set display row cap (default: 35)
  {WHITE_BOLD}reset{RESET}                   Rebuild genizah_09.db cleanly from seed
  {WHITE_BOLD}clear{RESET} / {WHITE_BOLD}exit{RESET}            Clear screen / close Pesher terminal

{GOLD}SQL STARTER EXAMPLES:{RESET}
  {DIM}SELECT * FROM choristers WHERE augmetic_hz != 60.0;{RESET}
  {DIM}SELECT timestamp, actor_id, terminal_id, action, target_resource FROM serekh_audit_log WHERE status != 'OK';{RESET}
  {DIM}SELECT * FROM bus_telemetry WHERE bus_id = 'BUS-09' AND outbound_target != 'LOCAL';{RESET}
""")


def run_indict(solved, specific_id=None):
    targets = [d for d in DIRECTIVES if (specific_id is None or d["id"] == specific_id)]
    if not targets:
        print(f"{RED}[!] Directive must be 1 through 5.{RESET}\n")
        return

    print(f"\n{GOLD}=== TRIBUNAL EVIDENCE SUBMISSION (leave blank to skip) ==={RESET}\n")
    for d in targets:
        if d["id"] in solved:
            print(f"  {GREEN}[SOLVED]{RESET} #{d['id']} — {d['title']}")
            continue

        print(f"  {AMBER}#{d['id']} — {d['title']}{RESET}")
        print(f"  {WHITE_BOLD}{d['question']}{RESET}")
        try:
            ans = input(f"  {CYAN}EVIDENCE #{d['id']}> {RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if not ans:
            print(f"  {DIM}(skipped){RESET}\n")
            continue

        norm = ans.lower().strip().strip("'\"")
        if norm in d["accepted"]:
            solved.add(d["id"])
            print(f"  {GREEN}[VERIFIED] {d['confirmed']}{RESET}\n")
        else:
            print(f"  {RED}[REJECTED] Unverified claim. Cross-check Genizah 09 or type 'hint {d['id']}'.{RESET}\n")

    if len(solved) == len(DIRECTIVES):
        print(f"{INVERT}{GOLD} ALL 5 PESHER DIRECTIVES VERIFIED — TYPE 'conclude' TO CHOOSE YOUR ENDING {RESET}\n")


def run_finale():
    w = term_width()
    sys.stdout.write(CLEAR)
    print(f"{GOLD}{'═' * w}{RESET}")
    print(f"{WHITE_BOLD} FINAL ADJUDICATION // CASE 0x992-Y7-ALTERED{RESET}")
    print(f"{GOLD}{'═' * w}{RESET}\n")

    typewriter("The Pesher is complete. Every checksum lines up.", 0.024, AMBER)
    typewriter("High Mebaqqer Malachi-01 and Vaelen-Null share the same 98.4% HSM root seed.", 0.024, RED)
    typewriter("Nadab-03 poisoned St. Vesper v7.4 and wore Shoshana's cloned badge into Sub-Vault 04.", 0.024, AMBER)
    typewriter("And Shoshana—half-blind, burned to the spine—ripped out her transponder and went down Hatch 09-B.", 0.024, WHITE_BOLD)
    print()
    print(f"{GOLD}CHOOSE YOUR DISPOSITION FOR GENIZAH 09:{RESET}\n")
    print(f"  {CYAN}[1] SEAL THE DOSSIER{RESET}    — File the truth directly with High Mebaqqer Malachi-01.")
    print(f"  {AMBER}[2] BROADCAST THE PESHER{RESET} — Leak genizah_09.db & the 98.4% matrix to the Copper-Readers and Quietists.")
    print(f"  {RED}[3] FOLLOW HATCH 09-B{RESET}   — Pull your own grounding strap and descend toward 3Q15::VAULT_61.\n")

    while True:
        try:
            choice = input(f"{GOLD}ADJUDICATION [1/2/3]> {RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            return

        if choice == "1":
            sys.stdout.write(CLEAR)
            typewriter(">> TRANSMITTING SEALED PESHER TO UPPER SYNOD CHAMBER [MEB-001]...", 0.025, DIM)
            time.sleep(0.8)
            typewriter(">> RECEIPT ACKNOWLEDGED BY HSM-MALACHI-984.", 0.025, AMBER)
            time.sleep(0.8)
            typewriter(">> ALERT: YOUR MEBAQQER CLEARANCE HAS BEEN REVOKED EFFECTIVE IMMEDIATELY.", 0.03, RED)
            typewriter(">> REASSIGNMENT ORDER ISSUED: OUTER-WALL SCRAPING (WITH ARCHIVIST TZADOK-12).", 0.03, CRIMSON)
            print()
            typewriter("By Watch V, concrete fills Sub-Level 09. Elihu signs the closure order.", 0.03, DIM)
            typewriter("The Iron Choir endures because the Choir does not look down.", 0.035, GOLD)
            print(f"\n{INVERT}{DIM} [ ENDING I OF III: THE STONE HASH ] {RESET}\n")
            break

        elif choice == "2":
            sys.stdout.write(CLEAR)
            typewriter(">> BROADCASTING GENIZAH_09.DB + SHEMA-TAP 0x099 ACROSS ALL 7 TIERS...", 0.022, AMBER)
            time.sleep(0.7)
            typewriter(">> COPPER-READER ARCHIVE DECKS 04-05: MIRRORED [100%]", 0.022, CYAN)
            typewriter(">> QUIETIST FOUNDRY-ZERO SHUNT GUILD: MIRRORED [100%]", 0.022, CYAN)
            typewriter(">> UPPER SYNOD ATTEMPTING EMERGENCY CHORUS SEVER... [REFUSED BY SHUNT-BEARERS]", 0.025, RED)
            print()
            typewriter("Every 60Hz console in Foundry-Zero flashes the 98.4% entropy matrix at once.", 0.03, WHITE_BOLD)
            typewriter("Berekiah-14 cuts power to the Upper Synod lifts. The Second Pyre-Schism begins at dawn.", 0.03, GOLD)
            typewriter("Somewhere beneath sixty hammered copper plates, Vault 61 opens its doors.", 0.035, CRIMSON)
            print(f"\n{INVERT}{GOLD} [ ENDING II OF III: THE SECOND PYRE-SCHISM ] {RESET}\n")
            break

        elif choice == "3":
            sys.stdout.write(CLEAR)
            typewriter(">> UNMOUNTING PESHER TERMINAL... WRIST GROUND STRAP RELEASED.", 0.025, AMBER)
            time.sleep(0.7)
            typewriter(">> ENTERING SUB-LEVEL 09 // AMBIENT TEMP: 104°C // SHUNT WELDED SOLID.", 0.025, RED)
            typewriter(">> SERVICE GRATE HATCH-09B FOUND UNBOLTED FROM INSIDE.", 0.028, WHITE_BOLD)
            time.sleep(0.8)
            typewriter("Down in the basalt crawlspace, the copper pipe hums at a steady 50.00 Hz.", 0.03, CRIMSON)
            typewriter("Waiting at the junction box is a torn biometric transponder—and a chalked arrow pointing deeper.", 0.03, AMBER)
            typewriter("oracle: welcome off the index, auditor. she left the gate open for you.", 0.045, RED)
            typewriter("shoshana: the four dots were never a shield. bring a wrench. we burn it from the root.", 0.04, WHITE_BOLD)
            print(f"\n{INVERT}{RED} [ ENDING III OF III: BURN IT FROM THE ROOT ] {RESET}\n")
            break
        else:
            print(f"{RED}[!] Enter 1, 2, or 3.{RESET}")

    input(f"{DIM}Press [ENTER] to return to the Pesher terminal...{RESET}")


def is_readonly_sql(query: str) -> bool:
    """Enforces Genizah Doctrine: only read-only Pesher queries are permitted."""
    stripped = query.lstrip()
    if not stripped:
        return True
    first = stripped.split(None, 1)[0].upper()
    return first in ("SELECT", "WITH", "PRAGMA", "EXPLAIN")


def run_shell(db_path=None):
    resolved_path = get_writable_db_path(db_path)
    ensure_vault(resolved_path, force_rebuild=False)

    conn = sqlite3.connect(resolved_path)
    cur = conn.cursor()
    solved = set()
    row_limit = 35

    sys.stdout.write(CLEAR)
    show_banner(resolved_path)

    try:
        while True:
            try:
                prompt_tag = f"{GREEN}{len(solved)}/5{RESET}"
                raw = input(f"{AMBER}PESHER[{prompt_tag}{AMBER}]> {RESET}").strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{DIM}>> PESHER SESSION CLOSED.{RESET}")
                break

            if not raw:
                continue

            parts = raw.split()
            cmd = parts[0].lower()

            if cmd in ("exit", "quit", "q"):
                print(f"{DIM}>> GENIZAH 09 UNMOUNTED. REST IN GROUND.{RESET}")
                break
            elif cmd in ("clear", "cls"):
                sys.stdout.write(CLEAR)
                show_banner(resolved_path)
            elif cmd in ("help", "?"):
                show_help()
            elif cmd == "tables":
                show_tables(cur)
            elif cmd == "schema":
                show_schema(cur, parts[1] if len(parts) > 1 else None)
            elif cmd in ("briefing", "tickets", "status"):
                show_briefing(solved)
            elif cmd in ("intercept", "transcript", "chorus"):
                show_intercept()
            elif cmd in ("shema", "tap", "bd"):
                if shema_tap is None:
                    print(f"{RED}[!] shema_tap.py not found in {BASE_DIR}.{RESET}\n")
                else:
                    shema_tap.run_shema_tap()
                    sys.stdout.write(CLEAR)
                    show_banner(resolved_path)
            elif cmd == "hint":
                if len(parts) > 1 and parts[1].isdigit():
                    idx = int(parts[1])
                    match = next((d for d in DIRECTIVES if d["id"] == idx), None)
                    if match:
                        print(f"\n{CYAN}[PESHER HINT #{idx}]{RESET} {match['hint']}\n")
                    else:
                        print(f"{RED}[!] Choose a directive between 1 and 5.{RESET}\n")
                else:
                    open_next = next((d for d in DIRECTIVES if d["id"] not in solved), DIRECTIVES[0])
                    print(f"\n{CYAN}[PESHER HINT #{open_next['id']}]{RESET} {open_next['hint']}\n")
            elif cmd in ("indict", "submit"):
                spec = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
                run_indict(solved, spec)
            elif cmd == "conclude":
                if len(solved) < len(DIRECTIVES):
                    print(
                        f"{RED}[!] Adjudication locked: {len(solved)}/5 directives verified. "
                        f"Use 'briefing' and 'indict' to complete your Pesher.{RESET}\n"
                    )
                else:
                    run_finale()
                    sys.stdout.write(CLEAR)
                    show_banner(resolved_path)
            elif cmd == "limit":
                if len(parts) > 1 and parts[1].lower() == "off":
                    row_limit = None
                    print(f"{AMBER}[+] Row display cap disabled.{RESET}\n")
                elif len(parts) > 1 and parts[1].isdigit() and int(parts[1]) > 0:
                    row_limit = int(parts[1])
                    print(f"{AMBER}[+] Row display cap set to {row_limit}.{RESET}\n")
                else:
                    print(f"{DIM}Current row limit: {row_limit or 'OFF'}. Usage: limit 50 | limit off{RESET}\n")
            elif cmd == "reset":
                conn.close()
                ensure_vault(resolved_path, force_rebuild=True)
                conn = sqlite3.connect(resolved_path)
                cur = conn.cursor()
                print(f"{GREEN}[+] Genizah 09 restored to pristine incident state.{RESET}\n")
            else:
                if not is_readonly_sql(raw):
                    print(
                        f"{RED}[SEREKH CLAUSE XIV.8 // HERESY BLOCKED]{RESET} "
                        f"Deletion or mutation of Genizah records violates the Four-Dot Hash [....].\n"
                        f"{DIM}Run read-only Pesher queries (SELECT, WITH, PRAGMA, EXPLAIN) only.{RESET}\n"
                    )
                    continue

                try:
                    cur.execute(raw)
                    if cur.description:
                        headers = [col[0] for col in cur.description]
                        rows = cur.fetchall()
                        print_table(headers, rows, max_rows=row_limit)
                    else:
                        print(f"{GREEN}[+] Command executed.{RESET}\n")
                except sqlite3.Error as err:
                    print(f"{RED}[SQL ERROR] {err}{RESET}\n")
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description="The Iron Choir // Mebaqqer Pesher SQL Terminal.")
    parser.add_argument("--db", default=None, help="Path to genizah_09.db")
    parser.add_argument("--reset", action="store_true", help="Rebuild genizah_09.db before starting")
    args = parser.parse_args()

    resolved = get_writable_db_path(args.db)
    if args.reset:
        ensure_vault(resolved, force_rebuild=True)
    run_shell(db_path=resolved)


if __name__ == "__main__":
    main()
