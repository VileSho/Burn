cat << 'EOF' > ~/Burn/burn.py
#!/usr/bin/env python3
"""
BURN // GENIZAH 09 — Unified Launcher
The Iron Choir :: Office of the Mebaqqer-Juris (Case Ref: 0x992-Y7-ALTERED)
"""

import os
import sys
import time
import shutil
import select
import textwrap
import argparse

# Enable ANSI escape sequences on Windows terminals (.exe compatibility)
if os.name == "nt":
    os.system("")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Explicit top-level imports so PyInstaller auto-bundles every module into the .exe
import first_contact
import reawaken
import shema_tap
import make_vault
import scry_shell

APP_VERSION = "1.0.0"

# ANSI Color Palette (unified across all modules)
AMBER = "\033[38;5;214m"
GOLD = "\033[38;5;220m"
CYAN = "\033[38;5;45m"
MAGENTA = "\033[38;5;201m"
GREEN = "\033[38;5;78m"
WHITE_BOLD = "\033[1;37m"
RED = "\033[38;5;196m"
CRIMSON = "\033[38;5;160m"
DARK_RED = "\033[38;5;88m"
DIM = "\033[2m"
INVERT = "\033[7m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
SHOW_CUR = "\033[?25h"


def clear_screen():
    sys.stdout.write(CLEAR)
    sys.stdout.flush()


def tzavoa_splash(duration: float = 1.6):
    """Monospace Tzavoa Studios boot splash (hyena + tarot + neon-chassis inspo)."""
    clear_screen()
    cols = shutil.get_terminal_size((100, 30)).columns
    border_w = max(56, min(cols - 4, 88))

    hyena_art = [
        "                  .-'''-.                  ",
        "                 /  . .  \\                 ",
        "       _...---..|  (o) (o) |  ..---..._   ",
        "   .-''  .:.:.  |   \\___/  |  .:.:.:.  ''-.",
        " .'  .:.:.:.:.:.:\\  /  ^  \\  /.:.:.:.:.:.:.",
        "/  .:.:.  .-'''-. \\/  /|  \\/ .-'''-.  .:.:.",
        "|  .:.:  /  *  * \\   / | \\   /  *  *  \\  .:|",
        "|  .:.: |   *  *  |  | | |  |  *  *   |  .:|",
        " \\  .:.  \\  *  *  /  | | |  \\  *  *  /  .:/",
        "  '-.  .: '-...-'   /_| |_\\   '-...-'  .-'",
        "     ''--.._________/     \\_________..--'' ",
        "           |  |  |               |  |  |   ",
        "           |__|__|               |__|__|   ",
    ]

    print(f"{MAGENTA}{'=' * border_w}{RESET}")
    print(f"{CYAN}[ARCANA // WANDS-01]{RESET}  {DIM}CHASSIS: NEON-ON-COPPER  |  VAULT: TZAVOA{RESET}")
    print(f"{MAGENTA}{'=' * border_w}{RESET}\n")

    for line in hyena_art:
        colored = (
            line.replace("(o)", f"{AMBER}(o){CYAN}")
            .replace("*", f"{MAGENTA}*{CYAN}")
        )
        print(f"{CYAN}{colored.center(border_w)}{RESET}")

    print()
    print(f"{AMBER}{'T Z A V O A   S T U D I O S'.center(border_w)}{RESET}")
    print(f"{DIM}{'PAINTED IN THE VAULT // FORENSIC & TERMINAL SYSTEMS'.center(border_w)}{RESET}")
    print(f"{MAGENTA}{'=' * border_w}{RESET}")
    print(f"{DIM}Press Enter to skip...{RESET}", end="", flush=True)

    # Non-blocking wait so automated or fast QA runs don't hang
    try:
        rlist, _, _ = select.select([sys.stdin], [], [], duration)
        if rlist:
            sys.stdin.readline()
    except Exception:
        time.sleep(duration)


TITLE_ART = f"""{RED}
    ██████╗ ██╗   ██╗██████╗ ███╗   ██╗
    ██╔══██╗██║   ██║██╔══██╗████╗  ██║
    ██████╔╝██║   ██║██████╔╝██╔██╗ ██║
    ██╔══██╗██║   ██║██╔══██╗██║╚██╗██║
    ██████╔╝╚██████╔╝██║  ██║██║ ╚████║
    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝{RESET}"""


def term_size():
    size = shutil.get_terminal_size((88, 26))
    return max(70, min(110, size.columns)), max(18, size.lines)


def resolve_asset(filename: str):
    """
    Locates static lore files across all runtime modes:
1. PyInstaller bundle (_MEIPASS)
2. Script directory (local dev / editable install)
3. Linux .deb shared asset directory (/usr/share/burn)
4. Current working directory
    """
    candidates = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(os.path.join(meipass, filename))
    candidates.extend([
        os.path.join(BASE_DIR, filename),
        os.path.join("/usr/share/burn", filename),
        os.path.join(os.getcwd(), filename),
    ])
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def pause(msg="Press [ENTER] to continue..."):
    try:
        input(f"\n{DIM}{msg}{RESET}")
    except (EOFError, KeyboardInterrupt):
        pass


def pager_view(filename: str, header_title: str, accent=AMBER):
    """
    Cross-platform terminal pager for reading pesher_incident_report.md and
    chorus_intercept.txt without relying on 'less' (Windows-safe).
    """
    path = resolve_asset(filename)
    if not path:
        print(f"\n{RED}[!] Evidence file '{filename}' not found in archive paths.{RESET}")
        pause()
        return

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        raw_lines = f.read().splitlines()

    wrap_lines = False
    offset = 0
    while True:
        width, height = term_size()
        page_size = max(10, height - 7)

        if wrap_lines:
            lines = []
            for line in raw_lines:
                lines.extend(
                    textwrap.wrap(line, width=width, replace_whitespace=False) or [""]
                )
        else:
            lines = raw_lines

        total_lines = len(lines)
        max_offset = max(0, total_lines - page_size)
        offset = max(0, min(offset, max_offset))

        sys.stdout.write(CLEAR)
        print(f"{accent}{'═' * width}{RESET}")
        pct = 100 if max_offset == 0 else int((offset / max_offset) * 100)
        wrap_state = "ON" if wrap_lines else "OFF"
        print(
            f"{WHITE_BOLD} {header_title}{RESET}  "
            f"{DIM}[{filename} | Lines {offset + 1}-{min(total_lines, offset + page_size)}/{total_lines} | {pct:3d}% | wrap:{wrap_state}]{RESET}"
        )
        print(f"{accent}{'═' * width}{RESET}")

        for line in lines[offset : offset + page_size]:
            rendered = line if wrap_lines else line[:width]
            if rendered.startswith("#"):
                print(f"{GOLD}{rendered}{RESET}")
            elif rendered.startswith(">"):
                print(f"{CYAN}{rendered}{RESET}")
            elif any(k in rendered for k in ("SLAG-CODE", "VAELEN-NULL", "VAULT_61", "REDACTED", "TERMINATED")):
                print(f"{RED}{rendered}{RESET}")
            else:
                print(rendered)

        print(f"{DIM}{'─' * width}{RESET}")
        print(
            f" {DIM}PAGER:{RESET} [{WHITE_BOLD}ENTER/n{RESET}] Next  "
            f"[{WHITE_BOLD}p{RESET}] Prev  [{WHITE_BOLD}t{RESET}] Top  "
            f"[{WHITE_BOLD}e{RESET}] End  [{WHITE_BOLD}w{RESET}] Wrap:{wrap_state}  "
            f"[{WHITE_BOLD}q{RESET}] Return to Menu"
        )
        try:
            cmd = input(f"{accent}view> {RESET}").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break

        if cmd in ("q", "quit", "exit"):
            break
        elif cmd == "w":
            wrap_lines = not wrap_lines
            offset = 0
        elif cmd in ("", "n", "next", "d", "down"):
            if offset >= max_offset:
                break
            offset += page_size
        elif cmd in ("p", "prev", "b", "back", "u", "up"):
            offset -= page_size
        elif cmd in ("t", "top"):
            offset = 0
        elif cmd in ("e", "end"):
            offset = max_offset


def run_full_campaign(db_path: str):
    """Plays Act I -> Interlude -> Act II -> Case Assignment -> Pesher SQL Audit."""
    first_contact.run_session()
    pause("ACT I COMPLETE — 90 minutes pass in false quietus. Press [ENTER] for Watch IV...")

    reawaken.run_reawaken()

    width, _ = term_size()
    sys.stdout.write(CLEAR)
    print(f"{RED}{'═' * width}{RESET}")
    print(f"{WHITE_BOLD} SUB-LEVEL 09 SEALED // BIOMET-TRACK: [/Null] // CASE 0x992-Y7-ALTERED{RESET}")
    print(f"{RED}{'═' * width}{RESET}\n")
    print(f"{AMBER}  Ninety minutes after Saint Vesper's Litany, Bus 0x09 welded shut.{RESET}")
    print(f"{AMBER}  High Mebaqqer Malachi-01 wants the case buried under concrete by Watch V.{RESET}")
    print(f"{CYAN}  Archivist Tzadok-12 smuggled genizah_09.db to your terminal before disappearing.{RESET}\n")
    print(f"  {WHITE_BOLD}[1]{RESET} Read the Mebaqqer Incident Dossier first ({GOLD}recommended{RESET})")
    print(f"  {WHITE_BOLD}[2]{RESET} Jump straight into the Pesher SQL Terminal\n")

    try:
        choice = input(f"{AMBER}campaign> {RESET}").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if choice != "2":
        pager_view("pesher_incident_report.md", "EVIDENCE 01 // PESHER FORENSIC DOSSIER", GOLD)

    scry_shell.run_shell(db_path=db_path)


def render_menu(db_path: str):
    width, _ = term_size()
    db_status = f"{GREEN}MOUNTED{RESET}" if os.path.exists(db_path) else f"{AMBER}UNFORGED (AUTO-BUILD){RESET}"

    sys.stdout.write(CLEAR)
    print(TITLE_ART)
    print(f"    {GOLD}THE IRON CHOIR // GENIZAH 09 FORENSIC ARCHIVE{RESET}  {DIM}v{APP_VERSION}{RESET}")
    print(f"    {DIM}CASE REF: 0x992-Y7-ALTERED  |  FOUR-DOT HASH: [....]  |  VAULT: {db_status}{RESET}")
    print(f"{AMBER}{'═' * width}{RESET}\n")

    print(f"  {GOLD}MAIN INVESTIGATION{RESET}")
    print(f"    {WHITE_BOLD}[1]{RESET} {RED}PLAY FULL CAMPAIGN{RESET}           {DIM}Act I -> Act II -> Dossier -> Pesher SQL Audit{RESET}")
    print(f"    {WHITE_BOLD}[2]{RESET} {AMBER}ENTER PESHER SQL TERMINAL{RESET}    {DIM}Interrogate genizah_09.db & submit verdict{RESET}\n")

    print(f"  {GOLD}RECOVERED EVIDENCE LOCKER{RESET}")
    print(f"    {WHITE_BOLD}[3]{RESET} {CYAN}EVIDENCE_01{RESET}  Pesher Forensic Dossier      {DIM}(pesher_incident_report.md){RESET}")
    print(f"    {WHITE_BOLD}[4]{RESET} {CYAN}EVIDENCE_02{RESET}  Official Chorus Transcript   {DIM}(chorus_intercept.txt){RESET}")
    print(f"    {WHITE_BOLD}[5]{RESET} {CRIMSON}RAW_0x099  {RESET}  Mount Shema-Tap Scrubber     {DIM}(3-channel BD telemetry){RESET}")
    print(f"    {WHITE_BOLD}[6]{RESET} {DIM}EVIDENCE_03{RESET}  Replay Act I: First Contact  {DIM}(first_contact.py){RESET}")
    print(f"    {WHITE_BOLD}[7]{RESET} {DIM}EVIDENCE_04{RESET}  Replay Act II: Reawaken      {DIM}(reawaken.py){RESET}\n")

    print(f"  {GOLD}MAINTENANCE{RESET}")
    print(f"    {WHITE_BOLD}[R]{RESET} Reset Genizah Vault   {DIM}(rebuild pristine genizah_09.db){RESET}")
    print(f"    {WHITE_BOLD}[Q]{RESET} Terminate Session\n")
    print(f"{AMBER}{'═' * width}{RESET}")


def interactive_menu(db_path: str):
    scry_shell.ensure_vault(db_path, force_rebuild=False)

    while True:
        render_menu(db_path)
        try:
            choice = input(f"{AMBER}burn> {RESET}").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{DIM}>> SESSION TERMINATED. REST IN GROUND.{RESET}")
            break

        if choice == "1":
            run_full_campaign(db_path)
        elif choice == "2":
            scry_shell.run_shell(db_path=db_path)
        elif choice == "3":
            pager_view("pesher_incident_report.md", "EVIDENCE 01 // PESHER FORENSIC DOSSIER", GOLD)
        elif choice == "4":
            pager_view("chorus_intercept.txt", "EVIDENCE 02 // OFFICIAL TRIBUNAL TRANSCRIPT", CYAN)
        elif choice == "5":
            shema_tap.run_shema_tap()
        elif choice == "6":
            first_contact.run_session()
            pause()
        elif choice == "7":
            reawaken.run_reawaken()
            pause()
        elif choice == "r":
            print()
            make_vault.build_vault(db_path=db_path, verbose=True)
            pause("Genizah 09 vault rebuilt cleanly. Press [ENTER]...")
        elif choice in ("q", "quit", "exit"):
            print(f"{DIM}>> GENIZAH 09 SEALED. REST IN GROUND.{RESET}")
            break


def parse_args():
    parser = argparse.ArgumentParser(
        prog="burn",
        description="BURN // Genizah 09 — Techno-Liturgical SQL Forensics Game",
    )
    parser.add_argument("--version", action="version", version=f"BURN v{APP_VERSION}")
    parser.add_argument("--db", default=None, help="Custom path for genizah_09.db")
    parser.add_argument("--reset", action="store_true", help="Wipe and rebuild genizah_09.db cleanly")
    parser.add_argument("--skip-intro", action="store_true", help="Jump straight into the Pesher SQL terminal")
    parser.add_argument("--campaign", action="store_true", help="Launch full campaign immediately")
    parser.add_argument("--act1", action="store_true", help="Run Act I (first_contact) only")
    parser.add_argument("--act2", action="store_true", help="Run Act II (reawaken) only")
    parser.add_argument("--shema", action="store_true", help="Mount raw 3-channel Shema-Tap scrubber")
    parser.add_argument("--dossier", action="store_true", help="Open Pesher Incident Dossier in pager")
    return parser.parse_args()


def main():
    args = parse_args()
    db_path = scry_shell.get_writable_db_path(args.db)

    try:
        if args.reset:
            make_vault.build_vault(db_path=db_path, verbose=True)
            time.sleep(0.6)

        if args.skip_intro:
            scry_shell.run_shell(db_path=db_path)
        elif args.campaign:
            tzavoa_splash()
            run_full_campaign(db_path)
        elif args.act1:
            first_contact.run_session()
        elif args.act2:
            reawaken.run_reawaken()
        elif args.shema:
            shema_tap.run_shema_tap()
        elif args.dossier:
            pager_view("pesher_incident_report.md", "EVIDENCE 01 // PESHER FORENSIC DOSSIER", GOLD)
        else:
            tzavoa_splash()
            interactive_menu(db_path)
    except KeyboardInterrupt:
        sys.stdout.write(SHOW_CUR + RESET + "\n>> [FORCED TERMINATION]\n")
    finally:
        sys.stdout.write(SHOW_CUR + RESET)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
EOF
