#!/usr/bin/env python3
"""
BURN // GENIZAH 09 — Unified Launcher
The Iron Choir :: Office of the Mebaqqer-Juris (Case Ref: 0x992-Y7-ALTERED)
"""

import os
import sys
import time
import shutil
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
        lines = f.read().splitlines()

    offset = 0
    while True:
        width, height = term_size()
        page_size = max(10, height - 7)
        total_lines = len(lines)
        max_offset = max(0, total_lines - page_size)
        offset = max(0, min(offset, max_offset))

        sys.stdout.write(CLEAR)
        print(f"{accent}{'═' * width}{RESET}")
        pct = 100 if max_offset == 0 else int((offset / max_offset) * 100)
        print(
            f"{WHITE_BOLD} {header_title}{RESET}  "
            f"{DIM}[{filename} | Lines {offset + 1}-{min(total_lines, offset + page_size)}/{total_lines} | {pct:3d}%]{RESET}"
        )
        print(f"{accent}{'═' * width}{RESET}")

        for line in lines[offset : offset + page_size]:
            if line.startswith("#"):
                print(f"{GOLD}{line}{RESET}")
            elif line.startswith(">"):
                print(f"{CYAN}{line}{RESET}")
            elif any(k in line for k in ("SLAG-CODE", "VAELEN-NULL", "VAULT_61", "REDACTED", "TERMINATED")):
                print(f"{RED}{line}{RESET}")
            else:
                print(line)

        print(f"{DIM}{'─' * width}{RESET}")
        print(
            f" {DIM}PAGER:{RESET} [{WHITE_BOLD}ENTER/n{RESET}] Next  "
            f"[{WHITE_BOLD}p{RESET}] Prev  [{WHITE_BOLD}t{RESET}] Top  "
            f"[{WHITE_BOLD}e{RESET}] End  [{WHITE_BOLD}q{RESET}] Return to Menu"
        )
        try:
            cmd = input(f"{accent}view> {RESET}").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break

        if cmd in ("q", "quit", "exit"):
            break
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
    # Act I: First Contact
    first_contact.run_session()
    pause("ACT I COMPLETE — 90 minutes pass in false quietus. Press [ENTER] for Watch IV...")

    # Act II: Reawaken
    reawaken.run_reawaken()

    # Transition Banner into Post-Incident Investigation
    width, _ = term_size()
    sys.stdout.write(CLEAR)
    print(f"{RED}{'═' * width}{RESET}")
    print(f"{WHITE_BOLD} SUB-LEVEL 09 SEALED // BIOMET-TRACK: [/Null] // CASE 0x992-Y7-ALTERED{RESET}")
    print(f"{RED}{'═' * width}{RESET}\n")
    print(f"{AMBER}  Ninety minutes after Saint Vesper's Litany, Bus 0x0
