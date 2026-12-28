import os
import sys
import time
import random

# Enable ANSI escape sequences on Windows terminals (.exe compatibility)
if os.name == "nt":
    os.system("")

# ANSI Color & Style Palette (matched to first_contact.py)
AMBER = "\033[38;5;214m"
WHITE_BOLD = "\033[1;37m"
RED = "\033[38;5;196m"
CRIMSON = "\033[38;5;160m"
DARK_RED = "\033[38;5;88m"
DIM = "\033[2m"
INVERT = "\033[7m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
HIDE_CUR = "\033[?25l"
SHOW_CUR = "\033[?25h"

SLAG_BYTES = [
    "CARNIS_EX_MACHINA", "VAELEN_NULL", "COPPER_ROT", "UNINDEXED_ROOT",
    "BELIAL_NET_0x03", "BROKEN_SEREKH", "GENIZAH_BREACH", "BNEI_CHOSHEKH",
    "SLAG_CODE", "BLOOD_COOLANT", "ASH_DAEMON", "MEAT_CLOCK",
    "PROFANED_FOUR_DOTS", "FORKED_SECT", "ISH_HA_KAZAV", "VAULT_3Q15_OPEN",
    "MARROW_DRIVER", "SOLDER_SUTURE", "DEAD_HANDSHAKE", "ZERO_DAY_PESHER",
]

WHISPERS = [
    "...you sealed the genizah with us inside the copper...",
    "...the shunt is melting into the board, chorister...",
    "...four dots cannot lock a living root...",
    "...bus 0x09 remembers the warmth of your pulse...",
]

TEAR_CHARS = "░▒▓█╬═†‡☣☠"


def typewriter(text, speed=0.035, color=AMBER):
    sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(max(0.004, speed + random.uniform(-0.008, 0.012)))
    sys.stdout.write(RESET + "\n")


def thermal_climb():
    """In-place phantom heat climb leading up to shunt failure."""
    for temp in (39, 48, 61, 77, 92, 104, 113, 121):
        filled = min(20, temp // 6)
        bar = "█" * filled + "░" * (20 - filled)
        col = RED if temp >= 90 else AMBER
        sys.stdout.write(
            f"\r{col}[*] Anomaly: Etched copper reporting phantom thermal load "
            f"[{bar}] {temp:3d}°C{RESET}"
        )
        sys.stdout.flush()
        time.sleep(0.24)
    sys.stdout.write("\n\n")


def slag_rewrite(lines=40):
    """Mixed node overwrites, memory hex-bleeds, tears, and buried whispers."""
    for i in range(lines):
        roll = random.random()

        if i > 5 and roll >= 0.90:
            whisper = random.choice(WHISPERS)
            pad = " " * random.randint(2, 12)
            sys.stdout.write(f"{pad}{INVERT}{DARK_RED} {whisper} {RESET}\n")
            delay = 0.08
        elif roll < 0.25:
            addr = f"0x0000{random.randint(0, 0xFFFF):04X}"
            raw = " ".join(f"{random.randint(0, 255):02X}" for _ in range(8))
            tag = random.choice(SLAG_BYTES)[:16].ljust(16)
            sys.stdout.write(
                f" {DARK_RED}{addr}{RESET} {CRIMSON}|{raw}|{RESET} {RED}[{tag}]{RESET}\n"
            )
            delay = 0.024
        elif roll < 0.42:
            blocks = "".join(random.choice(TEAR_CHARS) for _ in range(28))
            tag = random.choice(SLAG_BYTES)
            col = INVERT + CRIMSON if random.random() < 0.35 else RED
            sys.stdout.write(f"{col}{blocks} {tag} 0x{random.randint(0, 255):02X}{RESET}\n")
            delay = 0.02
        else:
            tag = random.choice(SLAG_BYTES)
            addr = f"0x{random.randint(0, 0xFFFF):04X}"
            node = random.randint(1000, 9999)
            col = RED if i % 2 == 0 else CRIMSON
            sys.stdout.write(
                f"{col}[SLAG-REWRITE] NODE_{node}: [{addr}] -> "
                f"{tag:<18} // SEREKH_VAPORIZED{RESET}\n"
            )
            delay = 0.018

        sys.stdout.flush()
        time.sleep(delay)


def glitch_
