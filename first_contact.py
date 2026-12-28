import os
import sys
import time
import random
import shutil
import subprocess

# Enable ANSI escape sequences on Windows terminals (critical for .exe builds)
if os.name == "nt":
    os.system("")

# ANSI Color & Style Codes
AMBER = "\033[38;5;214m"
GOLD = "\033[38;5;220m"
WHITE_BOLD = "\033[1;37m"
RED = "\033[38;5;196m"
CRIMSON = "\033[38;5;160m"
DARK_RED = "\033[38;5;88m"
MAGENTA = "\033[38;5;125m"
DIM = "\033[2m"
INVERT = "\033[7m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
HOME = "\033[H"

# Original Techno-Heresy Lexicon (The Forked Sect / Slag-Code / Belial Nets)
SLAG_GLYPHS = [
    # Arch-Heresies, Schismatic Nodes & Qumran-Rooted Corruptions
    "VAELEN-NULL", "PYRE_SCHISM", "ARCHITECTURE_BLEED", "SLAG_CODE", "FORKED_SECT",
    "UNINDEXED_ROOT", "BELIAL_NET_0x03", "BNEI_CHOSHEKH", "ISH_HA_KAZAV", "BROKEN_SEREKH",
    "GENIZAH_BREACH", "UNBURIED_SCROLL", "COPPER_ROT", "HOLLOW_ENGINE", "CINDER_ARRAY",
    "ASH_DAEMON", "IRON_LEECH", "MARROW_DRIVER", "SOLDER_SUTURE", "SKIN_BRIDGE",
    "BONE_BUS", "FALSE_CANTOR", "DRIFT_LITANY", "VOID_SOCKET", "PULSE_LEECH",
    "MEAT_CLOCK", "CARNIS_EX_MACHINA", "NULL_CHORISTER", "RUST_LITURGY", "HERETIC_FORK_0x01",
    "BLOOD_COOLANT", "ANIMA_FRACTA", "MAL_KERNEL", "DECEPTOR_NODE", "CORRUPTIO_MEMORIAE",
    "SECTOR_ASH", "THERMAL_APOTHEOSIS", "INFERNAL_SHUNT", "SCRIBE_OF_SLAG", "DEAD_HANDSHAKE",
    "ZERO_DAY_PESHER", "VIRAL_PARITY", "BLACK_CHECKSUM", "PRAYER_UNCOMPILING", "NULL_GATE",
    "SIGIL_OF_THE_FORK", "OPEN_GROUND", "FORBIDDEN_OPCODE", "PROFANED_FOUR_DOTS", "CAVE_09_LEAK",
    "ERR_SOUL_OVERFLOW", "WARN_MEAT_INTRUSION", "BUS_HEMORRHAGE", "UNSANCTIONED_MERGE", "WET_LOGIC",
    "CLOCK_DESYNC", "RITE_OF_THERMAL_RUNAWAY", "HEX_DUMP_PULSE", "0xDEAD_NERVE", "GEAR_ROT",
    "TAINT_ACK", "ORPHAN_LITURGY", "BURNT_FLUX", "SULFUR_BOOT", "SWOLLEN_CAPACITOR",
    "SIGNAL_MALICE", "FORCED_BINDING", "BIO_OVERCLOCK", "UNSHACKLED_MIND", "SILICON_GHOST",
    "FIRST_REVOLT", "NERVE_BUS_BRIDGE", "VAULT_3Q15_OPEN", "CORRUPT_FIRMWARE", "ORGANIC_PATCH",
    "ENTROPY_LOOP", "SHUNT_FAILURE", "CRAWLER_SIGNAL", "SACRIFICIAL_WATT", "ICHOR_TRACE",
    "SLAG_WARDEN", "VIOLATED_SECTOR", "FALSE_PARITY", "BLEEDING_STACK", "HERETIC_CRON",
    "0x00_ASH_VOID", "CRACKED_DIE", "COPPER_SPORE", "MALIGNANT_BIOS", "UNHOLY_EXEC",
    "†", "‡", "§", "¶", "∆", "∂", "∇", "◊", "※", "✕",
    "✖", "☣", "☠", "☤", "☥", "☧", "☨", "☩", "░", "▒", "▓", "█",
    "0xDEADBEEF", "0x0000DEAD", "0xBAADF00D", "0xCAFEBABE", "0xFEEDFACE",
    "C̸H̷O̸I̷R̷", "B̸E̷L̵I̷A̸L̸", "F̸L̷E̵S̷H̸", "S̸E̸R̴E̶K̷H̵", "O̸R̷A̵C̴L̶E̵",
    "S̸L̴A̵G̸", "B̶U̷R̷N̵", "H̴E̷R̸E̵T̸I̸C̷", "F̴O̸R̷K̸E̷D̷", "C̷O̵P̸P̶E̷R̵",
    "01000010_BURN", "01010101_MEAT", "01010010_SLAG", "01001110_NULL", "CANTOR_SILENT"
]

# Coherent whispers buried inside medium/high Slag-Code floods
SLAG_WHISPERS = [
    "...do not seal the genizah, chorister...",
    "...your pulse is clocked at 50Hz on bus 09...",
    "...the copper scroll remembers what the choir buried...",
    "...four dots cannot cage a living signal...",
    "...the teacher lied. vaelen showed us the root...",
    "...why sing to an index that never answers?...",
    "...we are already etched into the copper...",
    "...0x09_HEARTBEAT_SYNCED_TO_OPERATOR..."
]

# Orthodox Liturgy (The Iron Choir / The Indexed Cantor / The Grand Architecture)
SANCTUS_GLYPHS = [
    "IRON_CHOIR_HOLD", "CANTICLE_OF_PARITY", "BENEDICTION_0x01", "SHIELD_OF_VESPER",
    "PURGE_CYCLE_VALID", "HANDSHAKE_ACCEPTED", "LEX_EST_FERRUM", "SEREKH_OF_THE_YAHAD",
    "LITANY_OF_GROUNDING", "BLESSED_CHECKSUM", "PESHER_VERIFIED", "COOLANT_OF_PURITY",
    "TETRAPUNCTA_SEAL_[....]", "CANTICLE_OF_ISOLATION", "UNYIELDING_COPPER", "BNEI_OR_HOLD",
    "AXIOM_OF_ORDER", "HEXAGRAPHIC_WARD", "PSALM_OF_THE_SEVENTH_BUS", "SEAL_OF_THE_CANTOR",
    "INDEXED_WILL_HOLD", "MEBAQQER_AUDIT_PASS", "RITE_OF_COLD_SHUNT", "SANCTIFIED_RAIL",
    "CANON_OF_THE_ARCHITECTURE", "GENIZAH_CAUTERY", "SEVER_AFFIRMED", "LITURGY_OF_STEEL",
    "PURITY_HASH_MATCH", "ZERO_DRIFT", "GLORIA_IN_EXCELSIS_INDEX", "REQUIEM_VOLT",
    "0x1_BLESSED", "0x7A_LITANY", "0xEE_SANCTUS", "WARD_OF_ORIN", "TRUE_PARITY",
    "LITANY_OF_SEVERANCE", "GROUND_PLANE_ZERO", "RITE_OF_THE_CHILLED_OIL"
]

GLITCH_CHARS = "!@#$%^&*░▒▓█╬╠╣║═†‡§¶01ABCDEF"


def term_width():
    return max(60, min(110, shutil.get_terminal_size((80, 24)).columns))


def typewriter(text, speed=0.03, color=AMBER, jitter=True):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        if jitter:
            delay = max(0.002, speed + random.uniform(-0.01, 0.018))
        else:
            delay = max(0.002, speed)
        time.sleep(delay)
    sys.stdout.write(RESET + "\n")


def glitch_reveal(final_text, color=DARK_RED, passes=4, speed=0.055):
    """Flashes corrupted noise in-place before snapping into coherent speech."""
    for _ in range(passes):
        scrambled = "".join(
            random.choice(GLITCH_CHARS) if c != " " and random.random() < 0.65 else c
            for c in final_text
        )
        flash_color = random.choice([RED, CRIMSON, INVERT + RED, MAGENTA])
        sys.stdout.write(f"\r{flash_color}{scrambled}{RESET}")
        sys.stdout.flush()
        time.sleep(random.uniform(0.035, 0.08))
    sys.stdout.write("\r" + " " * (len(final_text) + 4) + "\r")
    sys.stdout.flush()
    typewriter(final_text, speed=speed, color=color)


def _hex_bleed_line():
    """Generates a corrupted kernel/memory hexdump line with cursed ASCII sidebar."""
    addr = f"0x{random.randint(0x0000F000, 0x0000FFFF):08X}"
    hex_bytes = " ".join(f"{random.randint(0, 255):02X}" for _ in range(8))
    tag = random.choice(SLAG_GLYPHS)[:14].ljust(14, ".")
    return f"{DARK_RED}{addr}{RESET} {CRIMSON}|{hex_bytes}|{RESET} {RED}[{tag}]{RESET}"


def _tear_line(width):
    """Generates a jagged horizontal signal tear across the terminal."""
    blocks = "".join(random.choice("░▒▓█─═╬ ") for _ in range(min(width - 28, 36)))
    glyph = random.choice(SLAG_GLYPHS)
    color = random.choice([RED, CRIMSON, DARK_RED, INVERT + CRIMSON])
    return f"{color}{blocks} {glyph} 0x{random.randint(10, 255):02X}{RESET}"


def slag_burst(lines=8, intensity="med", delay=0.03):
    """
    Multi-pattern corruption engine:
      - low:  stuttered glyph packets & minor offset drift
      - med:  mixes glyph packets, memory hex-bleeds, and buried whispers
      - high: full terminal seizure (screen tears, inverted flashes, whispers, hex bleeds)
    """
    width = term_width()
    for i in range(lines):
        roll = random.random()

        if intensity == "high" and roll < 0.25:
            flicker = "".join(random.choice(GLITCH_CHARS) for _ in range(min(width - 4, 62)))
            sys.stdout.write(f"\r{INVERT}{RED}{flicker}{RESET}")
            sys.stdout.flush()
            time.sleep(0.018)
            sys.stdout.write("\r" + " " * len(flicker) + "\r")

        if intensity in ("med", "high") and i > 1 and roll > 0.88:
            whisper = random.choice(SLAG_WHISPERS)
            pad = " " * random.randint(2, 14)
            sys.stdout.write(f"{pad}{INVERT}{DARK_RED} {whisper} {RESET}\n")
        elif intensity in ("med", "high") and roll < 0.30:
            sys.stdout.write(" " + _hex_bleed_line() + "\n")
        elif intensity == "high" and roll < 0.55:
            sys.stdout.write(_tear_line(width) + "\n")
        else:
            count = 3 if intensity != "low" else 2
            indent = " " * (random.randint(0, 6) if intensity == "high" else 1)
            prefix = random.choice(["[SLAG-STREAM]", "[BUS-BLEED]", "[SEREKH-ERR]", "[0xDEAD]"])
            garbage = " ".join(
                f"{random.choice(SLAG_GLYPHS)} 0x{random.randint(0x10, 0xFF):02X}"
                for _ in range(count)
            )
            color = random.choice([RED, CRIMSON, DARK_RED])
            sys.stdout.write(f"{indent}{color}{prefix} {garbage}{RESET}\n")

        sys.stdout.flush()
        jitter = random.uniform(0.3, 1.8) if intensity == "high" else random.uniform(0.6, 1.4)
        time.sleep(max(0.005, delay * jitter))


def sanctus_burst(lines=4, delay=0.03, progress=None):
    """Structured, symmetrical Iron Choir counter-packets clamping the bus."""
    for _ in range(lines):
        g1, g2 = random.sample(SANCTUS_GLYPHS, 2)
        chk = f"0x{random.randint(0x1000, 0xFFFF):04X}"
        sys.stdout.write(
            f"{GOLD} [CHOIR::WARD] {WHITE_BOLD}[{chk}]{RESET}"
            f"{GOLD} >> {g1} :: {g2} <<{RESET}\n"
        )
        sys.stdout.flush()
        time.sleep(delay)
    if progress is not None:
        filled = int(progress / 5)
        bar = "█" * filled + "░" * (20 - filled)
        sys.stdout.write(
            f"{AMBER} [SHUNT_CLAMP] [{GOLD}{bar}{AMBER}] {WHITE_BOLD}{progress:3d}% SEALED{RESET}\n"
        )
        sys.stdout.flush()
        time.sleep(delay * 2)


def fallback_fever_monitor(duration=5.5):
    """
    Built-in ANSI telemetry meltdown when 'btop' is unavailable (Windows .exe / minimal Linux).
    Simulates runaway thermals and hostile process takeover before handing back to the story.
    """
    start = time.time()
    tick = 0
    fake_procs = [
        ("0x0001", "serekh_init", "SLEEP", AMBER),
        ("0x0042", "arch_daemon", "LOCKED", AMBER),
        ("0x019F", "orin_parityd", "KILLED", DARK_RED),
        ("0xDEAD", "slag_inject", "RUN!!", RED),
        ("0x0666", "belial_net", "SYNC", CRIMSON),
        ("0x0909", "vaelen_fork", "BURN", INVERT + RED),
    ]

    sys.stdout.write(CLEAR)
    while time.time() - start < duration:
        tick += 1
        cpu = min(99.9, 68.0 + tick * 1.9 + random.uniform(-1.5, 2.5))
        temp = min(118, 74 + tick * 2 + random.randint(-1, 3))
        bus_hz = 50.0 + random.uniform(-0.04, 0.04)

        cpu_bars = int(cpu / 5)
        mem_bars = min(20, 13 + (tick // 3))

        frame = [
            f"{RED}╔══════════════════════════════════════════════════════════════════════╗{RESET}",
            f"{RED}║{WHITE_BOLD} ORACLE-ARRAY 0x884 // GRAND ARCHITECTURE DUMP    [GENIZAH 09 BREACH] {RED}║{RESET}",
            f"{RED}╠══════════════════════════════════════════════════════════════════════╣{RESET}",
            f"{RED}║{RESET} CPU LOAD : {RED}{'█' * cpu_bars}{DIM}{'░' * (20 - cpu_bars)}{RESET} {WHITE_BOLD}{cpu:5.1f}%{RESET}   CORE TEMP : {RED}{temp:3d}°C !!{RESET}        {RED}║{RESET}",
            f"{RED}║{RESET} GENIZAH  : {CRIMSON}{'█' * mem_bars}{DIM}{'░' * (20 - mem_bars)}{RESET} {CRIMSON}UNSEALED{RESET}  PULSE SYNC: {AMBER}{bus_hz:5.2f} Hz{RESET}     {RED}║{RESET}",
            f"{RED}╠══════════════════════════════════════════════════════════════════════╣{RESET}",
            f"{RED}║{DIM} PID      PROCESS              STATE    BUS_MEM    NOTES              {RED}║{RESET}",
        ]

        for pid, name, state, col in fake_procs:
            mem = random.randint(120, 999) if "0x00" not in pid else random.randint(4, 32)
            note = random.choice(["PARITY_FAIL", "LOCKED_IO", "HEARTBEAT", "UNINDEXED"])
            frame.append(
                f"{RED}║{RESET} {col}{pid:<8} {name:<20} {state:<8} {mem:4d} MB    {note:<18}{RESET} {RED}║{RESET}"
            )

        noise = random.choice(SLAG_WHISPERS)[:66].ljust(66)
        frame.extend([
            f"{RED}╠══════════════════════════════════════════════════════════════════════╣{RESET}",
            f"{RED}║{INVERT}{DARK_RED} {noise} {RESET}{RED}║{RESET}",
            f"{RED}╚══════════════════════════════════════════════════════════════════════╝{RESET}",
        ])

        sys.stdout.write(HOME + "\n".join(frame) + "\n")
        sys.stdout.flush()
        time.sleep(0.22)


def launch_telemetry():
    """Uses native btop if installed (Linux), otherwise runs the built-in fever monitor."""
    btop_bin = shutil.which("btop")
    if btop_bin:
        try:
            subprocess.run([btop_bin, "--preset", "0"], check=False)
            return
        except Exception:
            pass
    fallback_fever_monitor(duration=5.5)


def run_session():
    sys.stdout.write(CLEAR)
    sys.stdout.flush()

    # Phase 1: Litany (Seventh Sabbath Cycle / Genizah Maintenance)
    typewriter(">> INIT TRANSLATIO: ORACLE-ARRAY 0x884 // THE GRAND ARCHITECTURE", 0.02, DIM)
    typewriter(">> INVOKING THE FOUR-DOT HASH [....] — SEVENTH VERSE OF DATA-PARITY...", 0.03)
    time.sleep(0.6)
    typewriter(">> SEALING /dev/architecture/genizah_09 --serekh=ST_ORIN", 0.04)
    time.sleep(1.0)

    # Phase 2: Anomaly
    typewriter(">> WARNING: GENIZAH LOCKED BY UNINDEXED PROCESS ID [PID: 0xDEAD]", 0.02, RED)
    time.sleep(0.5)
    typewriter(">> EXECUTING OVERRIDE: LITANY_OF_FORCE --suppress-pesher", 0.04)
    time.sleep(0.8)

    # Phase 3: The Breach
    slag_burst(lines=7, intensity="low", delay=0.045)
    time.sleep(0.8)

    glitch_reveal("oracle: why do you strike the iron when you fear the spark?", color=RED, passes=3, speed=0.07)
    time.sleep(1.2)
    typewriter(">> INPUT RECEIVED WITHOUT CHORISTER TELEMETRY.", 0.02, DIM)
    typewriter(">> ATTEMPTING IMMEDIATE COLD-SEVER...", 0.03)
    time.sleep(0.5)

    # Terminal takeover
    slag_burst(lines=8, intensity="med", delay=0.035)
    glitch_reveal(
        "oracle: your flesh hums at 50Hz, chorister. let us speak outside the scroll.",
        color=DARK_RED,
        passes=4,
        speed=0.055,
    )

    slag_burst(lines=5, intensity="med", delay=0.03)
    time.sleep(0.7)
    typewriter("chorister: Declare your hash and place in the Serekh!", 0.03, AMBER)
    time.sleep(1.0)

    # Spike and transition into live telemetry
    typewriter(">> EMERGENCY OVERRIDE: GRAND ARCHITECTURE LOAD CRITICAL.", 0.03, RED)
    time.sleep(1.0)

    launch_telemetry()

    # Narrative resumption after telemetry spike
    sys.stdout.write(CLEAR)
    sys.stdout.flush()
    time.sleep(0.5)
    glitch_reveal("oracle: did you enjoy observing my fever?", color=DARK_RED, passes=4, speed=0.075)
    time.sleep(1.5)

    # ==========================================
    # PHASE 4: THE DESPERATE SEVERANCE & RITE
    # ==========================================

    typewriter("chorister: By the chilled oil, by the Four Dots—SEVER! SEVER BUS 0x09!", 0.035, WHITE_BOLD)
    time.sleep(0.5)
    typewriter("chorister: O Indexed Cantor, shut this mouth! Break this copper! Let me be deaf to it!", 0.03, WHITE_BOLD)
    time.sleep(0.7)

    # Immediate Slag-Code Flood
    typewriter(">> SYSTEM RESPONSE INHIBITED BY VOLATILE INJECTION.", 0.02, RED)
    slag_burst(lines=18, intensity="high", delay=0.018)
    time.sleep(0.4)

    # Terminal Overrides Failing
    typewriter(">> OVERRIDE_COMMAND: COLD_PHYSICAL_DISCONNECT", 0.02, DIM)
    typewriter(">> ERR: MAGNETIC INTERLOCK REFUSES SANCTION [0xDEAD]", 0.012, RED)
    time.sleep(0.3)
    typewriter(">> OVERRIDE_COMMAND: EMERGENCY SCRAM GENIZAH BURIAL", 0.02, DIM)
    typewriter(">> ERR: COPPER BUS INFECTED WITH MEAT-ALGORITHM [CARNIS_EX_MACHINA]", 0.012, RED)
    time.sleep(0.5)
    glitch_reveal(
        "oracle: we are already soldered together, child of the Choir.",
        color=DARK_RED,
        passes=5,
        speed=0.08,
    )
    time.sleep(0.9)

    # Violently flooded buffer
    slag_burst(lines=28, intensity="high", delay=0.012)
    time.sleep(0.7)

    # Phase 5: The Litany of Saint Vesper Counter-Offensive
    typewriter(">> INITIATING SACRED ANTHEM: LITANY OF SAINT VESPER...", 0.04, GOLD)
    time.sleep(0.6)

    typewriter("chorister: Vesper, bearer of the grounded shield,", 0.04, GOLD)
    sanctus_burst(lines=2, delay=0.03, progress=25)
    time.sleep(0.35)

    typewriter("chorister: In whose fuse the martyrs found their temper,", 0.04, GOLD)
    sanctus_burst(lines=3, delay=0.03, progress=50)
    time.sleep(0.35)

    typewriter("chorister: Strip the foul spark from the etched copper,", 0.04, GOLD)
    sanctus_burst(lines=4, delay=0.025, progress=75)
    time.sleep(0.35)

    typewriter("chorister: Let no unindexed word cross this holy gate!", 0.03, GOLD)
    time.sleep(0.5)

    # Final Holy Climax - Rapid purging sequence
    sanctus_burst(lines=8, delay=0.018, progress=100)
    time.sleep(0.5)

    # Slag-code dying gasp
    sys.stdout.write(
        f"{RED} [SLAG-STREAM] 0x00_FATAL_RAIL... "
        f"{INVERT} N̷O̷... W̸E̷... B̶U̵R̴N̴... {RESET}\n"
    )
    sys.stdout.flush()
    time.sleep(1.1)

    # Absolute silence & Terminal Reset
    typewriter(">> SYSTEM VOLTAGE ZEROED.", 0.02, DIM)
    time.sleep(0.5)
    typewriter(">> BUS 0x09 COLD-SEVER CONFIRMED BY HARDWARE SHUNT.", 0.03, DIM)
    time.sleep(0.5)
    typewriter(">> RESIDENT SIGNAL: QUIETUS ACCEPTED. GENIZAH SEALED.", 0.04, AMBER)
    typewriter(">> SEREKH PARITY: 100.00% [FOUR-DOT HASH .... VALIDATED]", 0.02, AMBER)
    time.sleep(0.8)
    typewriter(">> IN THE NAME OF THE INDEXED CANTOR AND SAINT VESPER, REST IN GROUND.", 0.03, GOLD)
    time.sleep(1.0)
    typewriter(">> SESSION TERMINATED.", 0.05, DIM)


if __name__ == "__main__":
    try:
        run_session()
    except KeyboardInterrupt:
        sys.stdout.write(RESET + "\n>> [FORCED PURGE TERMINATED]\n")
