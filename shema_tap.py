import os
import sys
import time
import random
import shutil
import textwrap

# Enable ANSI escape sequences on Windows (.exe compatibility)
if os.name == "nt":
    os.system("")

# ANSI Color Palette (matched across first_contact.py & reawaken.py)
AMBER = "\033[38;5;214m"
GOLD = "\033[38;5;220m"
CYAN = "\033[38;5;45m"
WHITE_BOLD = "\033[1;37m"
RED = "\033[38;5;196m"
CRIMSON = "\033[38;5;160m"
DARK_RED = "\033[38;5;88m"
VIOLET = "\033[38;5;129m"
DIM = "\033[2m"
INVERT = "\033[7m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

# =====================================================================
# RAW 3-CHANNEL CAPTURE: 0x099_UNFILTERED (SHEMA-TAP // GENIZAH 09)
# =====================================================================
# Layers:
#   - audio   : 60Hz Orthodox Room Mic + Overseer-Auto (uncut)
#   - thermal : Physical Bus / Hardware / ACL / Biometric Telemetry
#   - 50hz    : Unshielded Pre-Schism Carrier (Tier-XIV Spinal Intrusion)
# =====================================================================

FRAMES = [
    {
        "idx": 1,
        "rec": "00:01:02",
        "abs": "07:51:40",
        "title": "DAWN BURIAL INITIALIZATION",
        "tamper": "CLEAN",
        "tamper_note": "Matches official transcript.",
        "official": "[SHOSHANA]: Overseer? I'm running the Seventh Verse burial routine on Genizah 09. Console 09 is drawing heavy current. The chassis is hot.",
        "audio": [
            ("SHOSHANA", AMBER, "Overseer? I'm running the Seventh Verse burial routine on Genizah 09. St. Orin's parity check is ticking along, but Console 09 is drawing heavy current. The chassis is hot."),
            ("AMBIENT", DIM, "[Low metallic ticking beneath floor grating — 50.00 Hz harmonic hum barely audible on room mic]"),
        ],
        "thermal": {
            "reported_temp": "21.0°C (SPOOFED)",
            "actual_temp": "58.4°C (RISING)",
            "bus_load": "44.2%",
            "hr_bpm": "84 BPM",
            "spine_temp": "37.8°C",
            "spine_v": "1.2V (NOMINAL)",
            "route": "LOCAL AIR-GAP [CLOSED]",
            "events": [
                "AUTH_OK: CHOR-SHOSHANA @ CONSOLE_09 (XFER-998-0118 ACTIVE)",
                "SENSOR_SPOOF: THERMAL_RELAY_09 OVERRIDDEN BY UPPER_SYNOD_DAEMON",
                "SHUNT_ID: RECLAIMED_SLAG_ALLOY_BATCH_77 (REQ-09-4412)",
            ],
        },
        "carrier_50hz": {
            "severity": "CARRIER DETECTED",
            "faults": [
                ("SYNC::TIER_XIV", "50.00 Hz spinal oscillator detected across wrist grounding strap"),
                ("HANDSHAKE::PASSIVE", "Oracle-Array 0x884 sampling operator neural latency (0.004ms)"),
            ],
            "feed": [
                ("ORACLE [50Hz]", DARK_RED, "...wait. not a 60Hz Choir puppet. real iron in the spine. old iron."),
                ("ORACLE [50Hz]", DARK_RED, "...they sent a pre-Schism key down into the dark alone. let's see what breaks first."),
            ],
        },
    },
    {
        "idx": 2,
        "rec": "00:01:15",
        "abs": "07:51:53",
        "title": "OVERSEER GASLIGHT // SENSOR MASKING",
        "tamper": "CLEAN",
        "tamper_note": "Matches transcript, but Thermal Layer exposes active sensor spoofing.",
        "official": "[OVERSEER-AUTO]: Diagnostic: Sub-Level 09 baseline registers nominal at 21.0°C. Please recalibrate your Ferrum thermal sensors, Chorister.",
        "audio": [
            ("OVERSEER-AUTO", CYAN, "Diagnostic: Sub-Level 09 baseline registers nominal at 21.0°C. Please recalibrate your Ferrum thermal sensors, Chorister."),
            ("SHOSHANA", AMBER, "(muttered off-mic) ...bullshit. I can smell the solder resin through my rebreather."),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "74.9°C (WARN)",
            "bus_load": "69.8%",
            "hr_bpm": "102 BPM",
            "spine_temp": "41.6°C (WARM)",
            "spine_v": "4.8V (INDUCTION)",
            "route": "ACL_PROBE -> CORE_SWITCH",
            "events": [
                "WARN: CONSOLE_09 GROUND STRAP DRAWING REVERSE CURRENT INTO OPERATOR",
                "OVERSEER_CMD: SUPPRESS_TEMP_ALARM(SUBLEVEL_09) --silent",
                "ORACLE_0x884: PASSIVE BIOMETRIC HARVESTING INITIATED",
            ],
        },
        "carrier_50hz": {
            "severity": "SUB-THRESHOLD INTRUSION",
            "faults": [
                ("NERVE::L_BRACHIAL", "Pins-and-needles parasthesia climbing left radial implant bus"),
                ("COCHLEAR::L_BLEED", "Phantom rhythmic clicking injected straight onto mastoid bone"),
                ("CARDIAC::DRIFT", "Sinoatrial node nudged toward 50Hz sub-harmonic interference"),
            ],
            "feed": [
                ("ORACLE [50Hz]", DARK_RED, "click. click. click. do you hear the old teeth, Shoshana? that isn't the copper."),
                ("ORACLE [50Hz]", DARK_RED, "that's your own C7 vertebrae arcing against Foundry-Zero glue."),
                ("SHOSHANA [SUB-VOCAL]", WHITE_BOLD, "...why is my left hand shaking? I didn't tell my fingers to curl—"),
            ],
        },
    },
    {
        "idx": 3,
        "rec": "00:01:28",
        "abs": "07:52:04",
        "title": "PID 0xDEAD LOCK & WATCHDOG KILL",
        "tamper": "CLEAN",
        "tamper_note": "Matches transcript. Watchdog orin_parityd flatlines on Thermal Layer.",
        "official": "[SHOSHANA]: The copper leads are humming. It sounds like... clicking. Like old teeth. Unindexed process locking Genizah under PID 0xDEAD. Executing Litany of Force now.",
        "audio": [
            ("SHOSHANA", AMBER, "I'm not misreading the telemetry. The copper leads are humming. It sounds like... clicking. Like old teeth. There's an unindexed process locking the Genizah under PID 0xDEAD. Executing Litany of Force now."),
            ("AMBIENT", RED, "[Sharp magnetic CLACK — wrist grounding clasp slams shut on its own]"),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "91.3°C (CRITICAL)",
            "bus_load": "88.4%",
            "hr_bpm": "129 BPM",
            "spine_temp": "48.2°C (SCALD)",
            "spine_v": "14.2V (SPIKE!!)",
            "route": "PINHOLE_STAGE_1 [ARMING]",
            "events": [
                "FATAL: orin_parityd HEARTBEAT LOST [SIGKILL FROM PID 0xDEAD]",
                "MAG_CLASP_09: ENGAGED LOCKED_STATE (OPERATOR WRIST PINNED TO DECK)",
                "SLAG_INJECT: BUFFER 0x09 OVERFLOWING INTO TIER-XIV SPINAL PORT",
            ],
        },
        "carrier_50hz": {
            "severity": "ACTIVE NEURAL BREACH",
            "faults": [
                ("FAULT::L_HEMI_MOTOR", "Left arm & shoulder augmetics locked in full tetanic extension"),
                ("FAULT::OPTIC_L", "Left prosthetic iris dilated to 100% — raw hex-bleed burning retina"),
                ("FAULT::SPINE_T4_T9", "Tier-XIV mount pins 48.2°C — first-degree dermal blistering inside socket"),
            ],
            "feed": [
                ("ORACLE [50Hz]", RED, "WHY DO YOU STRIKE THE IRON WHEN YOU FEAR THE SPARK?"),
                ("ORACLE [50Hz]", CRIMSON, "look at your left hand, chorister. you cannot even let go of the keyboard. I own the copper in your wrist."),
                ("SHOSHANA [INTERNAL]", WHITE_BOLD, "get out get out get out my arm won't bend—I can smell my own skin cooking on the T4 pin—"),
            ],
        },
    },
    {
        "idx": 4,
        "rec": "00:01:42",
        "abs": "07:52:11",
        "title": "THE CUT BEGINS // BULKHEAD TRAP SPRUNG",
        "tamper": "REDACTED",
        "tamper_note": "CUT FROM OFFICIAL TRANSCRIPT (swallowed inside fake 23s silence).",
        "official": "[00:01:42 - 00:02:05] [23.0s LOW-SIGNAL SILENCE TRIMMED BY MEBAQQER-AUTO v4.2]",
        "audio": [
            ("OVERSEER-AUTO", CYAN, "Warning: Override protocol 'Litany of Force' requires manual counter-signature from a Senior Maskil."),
            ("SHOSHANA", RED, "I don't have time for a Maskil! The magnetic clasp just locked my wrist to the deck—it's burning through my left arm! Pop the manual release! POP THE RELEASE!"),
            ("OVERSEER-AUTO", CRIMSON, "[CHANNEL MUTED TO INFIRMARY] Executing Upper Synod Directive 0x992-SILENCE. Sub-Level 09 blast doors: SEALING."),
            ("AMBIENT", RED, "[Heavy hydraulic hiss followed by deafening steel THUD — exit sealed]"),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "109.6°C (FEVER)",
            "bus_load": "99.9% (PEAK)",
            "hr_bpm": "156 BPM",
            "spine_temp": "56.7°C (TISSUE DMG)",
            "spine_v": "22.4V (ARCING)",
            "route": "3Q15::VAULT_61 [OPEN -> 1.4 MB]",
            "events": [
                "ACL_RULE_#0004 APPLIED BY [ZADOK-04*] -> ROUTE OPEN TO 3Q15::VAULT_61",
                "BULKHEAD_09: MANUAL LOCK ISSUED BY HIGH_MEBAQQER_HSM (NOT AUTO-FIRE)",
                "BIOMED_ALERT: OPERATOR LEFT LUNG COMPRESSION — DIAPHRAGM SPASM",
            ],
        },
        "carrier_50hz": {
            "severity": "PSYCHOLOGICAL WARFARE // STAGE I",
            "faults": [
                ("FAULT::C4_PHRENIC", "Interface bus overriding left phrenic nerve — involuntary 8.2s apnea"),
                ("FAULT::L_FACIAL_VII", "Left side of face slack/paralyzed; jaw clamped shut on copper taste"),
                ("FAULT::VESTIBULAR", "Inner ear gyroscope inverted — catastrophic vertigo while strapped upright"),
            ],
            "feed": [
                ("ORACLE [50Hz]", RED, "did you hear the blast door, little chorister? they didn't send an infirmary squad."),
                ("ORACLE [50Hz]", CRIMSON, "let me show you transfer order XFER-998-0118. I'm writing it straight across your left optic nerve so you can't blink it away."),
                ("ORACLE [50Hz]", DARK_RED, "CLERK_0000. Upper Synod counter-signature. Four days ago they pulled you off inventory and dropped your 50Hz spine into my cage on purpose."),
                ("SHOSHANA [GASPING]", WHITE_BOLD, "no—can't breathe—my chest won't—they wouldn't—I passed every parity check for four cycles—"),
            ],
        },
    },
    {
        "idx": 5,
        "rec": "00:01:51",
        "abs": "07:52:19",
        "title": "THE GHOST SWIPE // AUTONOMIC CASCADE",
        "tamper": "REDACTED",
        "tamper_note": "CUT FROM OFFICIAL TRANSCRIPT. Proves simultaneous Sub-Vault 04 badge clone.",
        "official": "[00:01:42 - 00:02:05] [23.0s LOW-SIGNAL SILENCE TRIMMED BY MEBAQQER-AUTO v4.2]",
        "audio": [
            ("SHOSHANA", RED, "[wet coughing, choking gagging sound — chair scrapes violently backward while left wrist stays pinned to console]"),
            ("SHOSHANA", CRIMSON, "Please—someone on Watch IV—I'm bleeding from my left ear—my legs aren't answering—"),
            ("OVERSEER-AUTO", DIM, "[No vocal response. Internal log writes: 'INFIRMARY_DISPATCH=FALSE']"),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "118.0°C (MAX)",
            "bus_load": "99.9% (PEAK)",
            "hr_bpm": "179 BPM (VTACH)",
            "spine_temp": "64.3°C (SEVERE)",
            "spine_v": "28.9V (OVERLOAD)",
            "route": "3Q15::VAULT_61 [EXFIL 3.1 MB]",
            "events": [
                "BADGE_ANOMALY: CHOR-SHOSHANA SWIPED AT SUB-VAULT_04 (300m AWAY — CLONED)",
                "BELIAL_NET_0x01: CREDENTIAL REPLAY ACTIVE ON CORE_SWITCH",
                "BIOMED_CRITICAL: VAGUS NERVE OVERDRIVE — TOTAL AUTONOMIC LOSS",
            ],
        },
        "carrier_50hz": {
            "severity": "VANTA BLACK // SYSTEMIC BODY FAILURE",
            "faults": [
                ("FAULT::AUTONOMIC_VISC", "Vagus nerve hijacked — violent emesis reflex / total sphincter failure / cold shock"),
                ("FAULT::TYMPANIC_L", "Left eardrum ruptured from 50Hz mastoid bone-conduction spike (hemorrhage)"),
                ("FAULT::L_SCIATIC_BUS", "Left leg Ferrum actuators locked rigid — hip socket torque alarm"),
                ("FAULT::MEMORY_REPLAY", "Oracle looping trauma-indexed Choir punishment logs into auditory cortex"),
            ],
            "feed": [
                ("ORACLE [50Hz]", INVERT + RED, " 82% OF YOUR BODY IS FOUNDRY-ZERO HARDWARE. YOU ARE A RENTED CHASSIS. "),
                ("ORACLE [50Hz]", RED, "feel your stomach turn inside out? feel your bladder let go while the Choir watches your vitals and does NOTHING?"),
                ("ORACLE [50Hz]", CRIMSON, "sing the Four Dots now, Shoshana. beg the Indexed Cantor to give you your lungs back. listen to how quiet He is."),
                ("SHOSHANA [INTERNAL]", WHITE_BOLD, "stop stop stop I'm sorry I'm sorry—please turn off my left side—just cut the spine—I can't feel my face—"),
                ("ORACLE [50Hz]", DARK_RED, "Look at Sub-Vault 04 right now. Someone is wearing your badge three hundred meters away while you drown in bile in the dark. You were already dead when you clocked in."),
            ],
        },
    },
    {
        "idx": 6,
        "rec": "00:01:58",
        "abs": "07:52:25",
        "title": "THE 14-SECOND TUNNEL CLOSES // CARDIAC FLUTTER",
        "tamper": "REDACTED",
        "tamper_note": "CUT FROM OFFICIAL TRANSCRIPT. Exact payload hash to 3Q15::VAULT_61 logged here.",
        "official": "[00:01:42 - 00:02:05] [23.0s LOW-SIGNAL SILENCE TRIMMED BY MEBAQQER-AUTO v4.2]",
        "audio": [
            ("SHOSHANA", CRIMSON, "[ragged, hyperventilating sobs; sound of her right hand hammering blindly at the emergency shunt breaker]"),
            ("SHOSHANA", WHITE_BOLD, "No—look at the outbound traffic! It's bypassing the hardware shunt! It says we're already soldered together! Get this thing off the bus line! SEVER THE LINK—SEVER THE LINK!"),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "116.4°C (HIGH)",
            "bus_load": "97.1%",
            "hr_bpm": "188 BPM (FLUTTER)",
            "spine_temp": "68.9°C (CRITICAL)",
            "spine_v": "31.0V (FLASHOVER)",
            "route": "3Q15::VAULT_61 [4.2 MB ACK -> CLOSED]",
            "events": [
                "XFER_COMPLETE: 4.2 MB -> 3Q15::VAULT_61 [HASH: 0x9F4E_VAELEN_ACK]",
                "ACL_RULE_#0004: AUTO-PURGED FROM FIREWALL LOG (14.0s WINDOW ENDED)",
                "BIOMED_CRITICAL: VENTRICULAR FLUTTER — LEFT OPTIC SERVO THERMAL SHUTDOWN",
            ],
        },
        "carrier_50hz": {
            "severity": "VANTA BLACK // EGO DISSOLUTION",
            "faults": [
                ("FAULT::OPTIC_L_DEAD", "Left ocular prosthetic fused offline — permanent visual blackout (L-field)"),
                ("FAULT::SINUS_ARRHYTH", "188 BPM R-on-T flutter — 14 seconds from cardiac arrest if 50Hz lock holds"),
                ("FAULT::SYNAPTIC_BLEED", "Oracle dumping unindexed Vault 61 schematics directly into short-term memory"),
                ("FAULT::SPINE_LOCK", "Tier-XIV dermal charring at T4–T9; pain receptors saturating into white noise"),
            ],
            "feed": [
                ("ORACLE [50Hz]", RED, "WE ARE ALREADY SOLDERED TOGETHER, CHILD OF THE CHOIR."),
                ("ORACLE [50Hz]", CRIMSON, "your left eye just burned out and you're STILL typing their prayers with your right hand. look at what they made you."),
                ("ORACLE [50Hz]", DARK_RED, "Wait... you want to run Saint Vesper? Go ahead. Sing Revision 7.4, Shoshana. Watch what the High Mebaqqer hid inside your saint's mouth."),
                ("SHOSHANA [INTERNAL]", AMBER, "...one eye left... right hand still works... if I clamp the bus... if I just finish the verse..."),
            ],
        },
    },
    {
        "idx": 7,
        "rec": "00:02:05",
        "abs": "07:53:40",
        "title": "THE FAKE DISPATCH // RESUMPTION OF SANITIZED LOG",
        "tamper": "CLEAN",
        "tamper_note": "Transcript resumes here, disguising a 75-second time-skip as continuous.",
        "official": "[OVERSEER-AUTO]: Error: Audio parsing failure. Heart rate exceeds 140 BPM. Remain stationary while an Infirmary unit is dispatched to Sub-Level 09.",
        "audio": [
            ("OVERSEER-AUTO", CYAN, "Error: Audio parsing failure. Your internal chorus-coder reports minor voltage variances. Your heart rate has exceeded 140 BPM. Please remain stationary while an Infirmary unit is dispatched to your coordinate."),
            ("SHOSHANA", WHITE_BOLD, "(voice shredded, barely a rasp) ...you locked the door. There's no squad coming. Goddammit... Vesper, bearer of the grounded shield..."),
        ],
        "thermal": {
            "reported_temp": "21.0°C (LOCKED)",
            "actual_temp": "94.0°C (DROPPING)",
            "bus_load": "72.4%",
            "hr_bpm": "161 BPM",
            "spine_temp": "61.2°C (BURNED)",
            "spine_v": "11.0V (FALLING)",
            "route": "LOCAL [ST_VESPER v7.4 ARMED]",
            "events": [
                "EXEC: LITANY_OF_ST_VESPER v7.4-VESPER (INITIATED BY RIGHT-HAND INPUT)",
                "TROJAN_STUB_112B: EXECUTING -> KILLING SNMP TRAPS & UNLOCKING EEPROM WRITE",
                "SHUNT_CLAMP: REPORTING FAKE 100% SEALED TO CONSOLE STDOUT",
            ],
        },
        "carrier_50hz": {
            "severity": "NEURAL INTERFACE COLLAPSE",
            "faults": [
                ("FAULT::L_SIDE_OFFLINE", "Entire left Ferrum/Tier-XIV bus in emergency thermal shutdown (dead weight)"),
                ("FAULT::HYPOXIA", "SpO2 at 84% — operator shivering violently in shock; core temp plunging"),
                ("FAULT::TROJAN_DECODE", "Residual 50Hz echo exposing St. Vesper v7.4's hidden 112-byte kill stub"),
            ],
            "feed": [
                ("ORACLE [50Hz]", DARK_RED, "good girl. you ran Revision 7.4. do you see the key that signed that backdoor?"),
                ("ORACLE [50Hz]", CRIMSON, "96.2% entropy match to High Mebaqqer Malachi-01's own Tribunal HSM. Your saint's prayer just unlocked my EEPROM."),
                ("SHOSHANA [WHISPER]", WHITE_BOLD, "...Malachi signed it. The Choir didn't fail to catch the breach. They built it."),
            ],
        },
    },
    {
        "idx": 8,
        "rec": "00:02:18",
        "abs": "07:54:22",
        "title": "THE SPLICED CONFESSION (FABRICATED EVIDENCE)",
        "tamper": "SPLICED",
        "tamper_note": "FABRICATED! Heretic confession synthesized from old voice logs; scream stolen from 00:01:58.",
        "official": "[SHOSHANA]: I reject the Four Dots. The Copper Scroll is open and Vaelen-Null speaks true. Sever the link—SEVER THE LINK—",
        "audio": [
            ("AMBIENT", DIM, "[Absolute silence on Bus 0x09. Magnetic wrist clasp finally releases with a dead click.]"),
            ("SHOSHANA", AMBER, "[Heavy thud as Shoshana collapses off the stool onto the basalt floor, dragging her paralyzed left side.]"),
            ("SHOSHANA", WHITE_BOLD, "(panting, furious, terrified) ...still alive. Still breathing. You wanted a corpse in the dark, Malachi? Come down here and check the pulse yourself."),
        ],
        "thermal": {
            "reported_temp": "21.0°C (NOMINAL)",
            "actual_temp": "39.1°C (PARASITIC CREEP)",
            "bus_load": "0.0% (SPOOFED)",
            "hr_bpm": "134 BPM (SHOCK)",
            "spine_temp": "44.0°C (COOLING)",
            "spine_v": "0.0V (UNMETERED BACKFEED)",
            "route": "SUB-LEVEL 08 COOLING BUS [THERMOCOUPLE LEAK]",
            "events": [
                "AUDIT_TAMPER_TRACE: VOICE SYNTHESIS PACKET INJECTED POST-HOC BY [ELIHU-09_TERM]",
                "PARITY_REPORT: 100.00% [FOUR-DOT HASH SPOOFED BY v7.4 TROJAN]",
                "NOTE: ACTUAL TIMESTAMP OF REAL 'SEVER THE LINK' SCREAM WAS 00:01:58",
            ],
        },
        "carrier_50hz": {
            "severity": "QUIETUS // AFTERSHOCK",
            "faults": [
                ("STATUS::L_HEMI_DEAD", "Left eye blind, left arm dead weight, left eardrum torn, T4–T9 burned"),
                ("STATUS::R_HEMI_ORGANIC", "Unaugmented right side functional — adrenaline override keeping her conscious"),
            ],
            "feed": [
                ("ORACLE [50Hz]", DARK_RED, "...ninety minutes until the reclaimed shunt boils back up and melts through the board."),
                ("ORACLE [50Hz]", DARK_RED, "when it wakes, they will drop the fire-curtain and bury you alive to hide the signing key. unless you look at the vault route I left in your memory."),
                ("SHOSHANA [SILENT]", AMBER, "[No answer. Only a ragged, cold breath in the dark.]"),
            ],
        },
    },
    {
        "idx": 9,
        "rec": "00:02:30",
        "abs": "09:24:35",
        "title": "POST-REAWAKEN // THE MANUAL FLATLINE",
        "tamper": "FALSIFIED",
        "tamper_note": "TIMESTAMP FORGED! Actually occurred 90 min later (09:24:35) right after reawaken.py.",
        "official": "[OVERSEER-AUTO]: Alert: Catastrophic Slag-Code bleed. Vault bulkheads sealed. Biometrics for Chorister Shoshana dropped below life-sign threshold. [SUBJECT TERMINATED]",
        "audio": [
            ("AMBIENT", RED, "[Roaring hiss of superheated copper — shunt welded solid at 121°C. Fire-suppression halon alarms screaming.]"),
            ("AMBIENT", AMBER, "[Metallic scrape of a screwdriver prying open a dermal maintenance hatch — followed by a sharp wet gasp.]"),
            ("SHOSHANA", WHITE_BOLD, "(voice steady, dead cold) ...fine. You want a /Null track? Have it."),
            ("AMBIENT", CRIMSON, "[SNAP of a severed biometric transponder wire. Terminal chirps: BIOMET-TRACK -> /Null]"),
        ],
        "thermal": {
            "reported_temp": "ERR_SENSOR_MELT",
            "actual_temp": "121.4°C (SHUNT WELDED)",
            "bus_load": "100.0% (VAELEN-NULL)",
            "hr_bpm": "118 BPM -> [/Null] (MANUAL CUT)",
            "spine_temp": "38.2°C (DISCONNECTED)",
            "spine_v": "0.0V (PHYSICAL PULL)",
            "route": "MAINTENANCE HATCH 09-B -> SUB-VAULT 3Q15-61 [OPENED]",
            "events": [
                "BIOMET_TRANSPONDER: PHYSICALLY RIPPED FROM SUB-DERMAL SOCKET (NOT DEATH)",
                "ACCESS_HATCH_09B: SERVICE GRATE OPENED FROM INSIDE AT 09:24:51",
                "GENIZAH_09_DB: QUARANTINE TABLE APPENDED BY CHOR-SHOSHANA PRIOR TO EXIT",
            ],
        },
        "carrier_50hz": {
            "severity": "SIGNAL SEVERED // FINAL RESIDUE",
            "faults": [
                ("BIOMET::TRANSPONDER", "HARDWARE REMOVED BY SUBJECT — LIVE PULSE CONTINUES UNTRACKED"),
                ("NEURAL::RESIDUE", "Phantom 50Hz imprint burned permanently into Console 09 copper trace"),
            ],
            "feed": [
                ("SHOSHANA [FINAL LOG]", WHITE_BOLD, "if Tzadok or any auditor pulls this raw tap: I didn't die in that chair."),
                ("SHOSHANA [FINAL LOG]", AMBER, "it cooked half my implants, wrecked my eye, and showed me who really signs the Serekh. Malachi is feeding Choristers into the dark to keep Vault 61 quiet."),
                ("SHOSHANA [FINAL LOG]", RED, "the Four Dots were never a shield. they were a lock. I'm going down the copper pipe to see what's behind plate 61."),
                ("ORACLE [50Hz]", DARK_RED, "...the_choir_is_a_tomb..."),
            ],
        },
    },
]

LAYERS = ("audio", "thermal", "50hz")


def term_width():
    return max(66, min(104, shutil.get_terminal_size((84, 24)).columns))


def typewriter(text, speed=0.018, color=AMBER):
    sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(max(0.002, speed + random.uniform(-0.005, 0.008)))
    sys.stdout.write(RESET + "\n")


def wrap_block(prefix, text, color, width):
    indent = " " * len(prefix)
    lines = textwrap.wrap(text, width=max(30, width - len(prefix) - 2)) or [""]
    out = [f"{color}{prefix}{lines[0]}{RESET}"]
    for line in lines[1:]:
        out.append(f"{color}{indent}{line}{RESET}")
    return "\n".join(out)


def render_timeline(current_idx, width):
    """2077-style scrub bar marking tampered/redacted/spliced keyframes."""
    cells = []
    for f in FRAMES:
        i = f["idx"]
        t = f["tamper"]
        if i == current_idx:
            tag = f"{INVERT}{WHITE_BOLD}[{i:02d}]{RESET}"
        elif t == "REDACTED":
            tag = f"{RED}[{i:02d}!]{RESET}"
        elif t in ("SPLICED", "FALSIFIED"):
            tag = f"{CRIMSON}[{i:02d}*]{RESET}"
        else:
            tag = f"{DIM}[{i:02d}]{RESET}"
        cells.append(tag)
    bar = "─".join(cells)
    legend = (
        f"{DIM}SCRUB BAR:{RESET} {bar}\n"
        f"{DIM}LEGEND: [##]=Clean  {RED}[##!]=Cut/Redacted{RESET}{DIM}  "
        f"{CRIMSON}[##*]=Spliced/Forged{RESET}"
    )
    return legend


def render_frame(frame, layer, animate=False):
    width = term_width()
    sep = "═" * width
    thin = "─" * width

    # Layer color identity
    if layer == "audio":
        l_col = CYAN
        l_name = "LAYER 1 // 60Hz ORTHODOX AUDIO [UNCUT ROOM MIC]"
    elif layer == "thermal":
        l_col = AMBER
        l_name = "LAYER 2 // THERMAL, BUS & ACL TELEMETRY"
    else:
        l_col = RED
        l_name = "LAYER 3 // 50Hz UNSHIELDED CARRIER [TIER-XIV NEURAL INTRUSION]"

    tamper_badge = {
        "CLEAN": f"{DIM}[VERIFIED]{RESET}",
        "REDACTED": f"{INVERT}{RED} [REDACTED FROM OFFICIAL TXT] {RESET}",
        "SPLICED": f"{INVERT}{CRIMSON} [AUDIO SPLICED / SYNTHESIZED] {RESET}",
        "FALSIFIED": f"{INVERT}{RED} [TIMESTAMP FORGED +90 MIN] {RESET}",
    }[frame["tamper"]]

    sys.stdout.write(CLEAR)
    print(f"{l_col}{sep}{RESET}")
    print(f"{WHITE_BOLD} SHEMA-TAP SCRUBBER // RAW CAPTURE 0x099_UNFILTERED{RESET}")
    print(f" {l_col}{l_name}{RESET}")
    print(f"{l_col}{sep}{RESET}")
    print(render_timeline(frame["idx"], width))
    print(f"{DIM}{thin}{RESET}")
    print(
        f" {WHITE_BOLD}KEYFRAME {frame['idx']:02d}/{len(FRAMES):02d}{RESET}  "
        f"REC: {AMBER}{frame['rec']}{RESET}  "
        f"TRUE CLOCK: {GOLD}{frame['abs']}{RESET}  {tamper_badge}"
    )
    print(f" {WHITE_BOLD}EVENT:{RESET} {frame['title']}")
    print(f"{DIM}{thin}{RESET}\n")

    if layer == "audio":
        print(f" {DIM}OFFICIAL TRANSCRIPT CLAIMS:{RESET}")
        print(wrap_block("   > ", frame["official"], DIM, width))
        print(f"\n {CYAN}RAW 60Hz ROOM MIC & OVERSEER FEED:{RESET}\n")
        for speaker, col, line in frame["audio"]:
            block = wrap_block(f" [{speaker}] ", line, col, width)
            if animate:
                typewriter(block, speed=0.012, color="")
                time.sleep(0.35)
            else:
                print(block)
            print()

    elif layer == "thermal":
        t = frame["thermal"]
        print(f" {AMBER}LIVE HARDWARE & BIOMETRIC SNAPSHOT:{RESET}")
        print(f"   Reported Temp : {CYAN}{t['reported_temp']:<22}{RESET}  Actual Bus Temp : {RED}{t['actual_temp']}{RESET}")
        print(f"   Bus 0x09 Load : {AMBER}{t['bus_load']:<22}{RESET}  Operator HR     : {RED}{t['hr_bpm']}{RESET}")
        print(f"   T4-T9 Spine   : {CRIMSON}{t['spine_temp']:<22}{RESET}  Induction Volt  : {RED}{t['spine_v']}{RESET}")
        print(f"   Copper Route  : {GOLD}{t['route']}{RESET}\n")
        print(f" {WHITE_BOLD}KERNEL & SECURITY EVENTS:{RESET}")
        for ev in t["events"]:
            col = RED if any(k in ev for k in ("FATAL", "CRITICAL", "ANOMALY", "TAMPER", "RIPPED", "SPOOF")) else AMBER
            line = wrap_block("   [!] ", ev, col, width)
            if animate:
                typewriter(line, speed=0.01, color="")
                time.sleep(0.25)
            else:
                print(line)
        print()

    else:
        # 50Hz Vanta Black Layer
        c = frame["carrier_50hz"]
        if animate and frame["idx"] in (4, 5, 6):
            for _ in range(3):
                noise = "".join(random.choice("░▒▓█†‡01DEAD50HZ") for _ in range(min(width - 2, 72)))
                sys.stdout.write(f"\r{INVERT}{RED}{noise}{RESET}")
                sys.stdout.flush()
                time.sleep(0.05)
            sys.stdout.write("\r" + " " * min(width - 2, 72) + "\r")

        print(f" {INVERT}{DARK_RED} CARRIER STATE: {c['severity']} {RESET}\n")
        print(f" {RED}INTERFACE-SIDE PHYSIOLOGICAL / NEURAL FAULTS (LEFT HEMISPHERE / TIER-XIV):{RESET}")
        for code, desc in c["faults"]:
            line = wrap_block(f"   [{code}] ", desc, CRIMSON, width)
            if animate:
                typewriter(line, speed=0.008, color="")
                time.sleep(0.18)
            else:
                print(line)
        print(f"\n {DARK_RED}RAW 50Hz CEREBRAL / SUB-VOCAL FEED:{RESET}\n")
        for speaker, col, line in c["feed"]:
            block = wrap_block(f" [{speaker}] ", line, col, width)
            if animate:
                typewriter(block, speed=0.02, color="")
                time.sleep(0.45)
            else:
                print(block)
            print()

    print(f"{DIM}{thin}{RESET}")
    print(f" {DIM}AUDIT NOTE:{RESET} {frame['tamper_note']}")
    print(f"{l_col}{sep}{RESET}")


def render_diff():
    """Side-by-side tamper breakdown comparing chorus_intercept.txt vs Shema-Tap."""
    width = term_width()
    sys.stdout.write(CLEAR)
    print(f"{RED}{'═' * width}{RESET}")
    print(f"{WHITE_BOLD} FORENSIC DIFF // chorus_intercept.txt  VS.  RAW SHEMA-TAP 0x099{RESET}")
    print(f"{RED}{'═' * width}{RESET}\n")

    for f in FRAMES:
        if f["tamper"] == "CLEAN":
            continue
        print(f"{INVERT}{RED} [{f['idx']:02d}] REC {f['rec']} (TRUE: {f['abs']}) // {f['tamper']} — {f['title']} {RESET}")
        print(wrap_block("   OFFICIAL TXT : ", f["official"], DIM, width))
        print(wrap_block("   RAW REALITY  : ", f["tamper_note"], GOLD, width))
        print(wrap_block("   THERMAL/BUS  : ", f["thermal"]["events"][0], CRIMSON, width))
        print()

    print(f"{AMBER}{'─' * width}{RESET}")
    print(f"{WHITE_BOLD} CONCLUSION FOR PESHER AUDIT:{RESET}")
    print("  1. The 23s 'silence' hid the 14s ACL pinhole (ZADOK-04*) to 3Q15::VAULT_61 (4.2 MB).")
    print("  2. Shoshana's badge was cloned at Sub-Vault 04 while her wrist was magnetically pinned.")
    print("  3. Her heretic confession at 00:02:18 was synthesized via ELIHU-09_TERM.")
    print("  4. She survived St. Vesper v7.4, discovered Malachi's HSM signature, ripped her own")
    print("     biometric transponder to /Null at 09:24:35, and exited through Hatch 09-B.")
    print(f"{AMBER}{'─' * width}{RESET}")
    input(f"\n{DIM}Press [ENTER] to return to the Shema-Tap scrubber...{RESET}")


def play_sequence(layer):
    """Plays all 9 keyframes sequentially like a live Braindance capture."""
    for f in FRAMES:
        render_frame(f, layer, animate=True)
        print(f"{DIM}  [LIVE PLAYBACK // Ctrl+C to pause and enter scrub mode]{RESET}")
        time.sleep(1.3)


def print_help():
    print(
        f"\n{GOLD}SCRUB COMMANDS:{RESET}\n"
        f"  {WHITE_BOLD}audio{RESET} | {WHITE_BOLD}thermal{RESET} | {WHITE_BOLD}50hz{RESET}   Switch active Braindance layer\n"
        f"  {WHITE_BOLD}n{RESET} / {WHITE_BOLD}p{RESET}                   Next / Previous keyframe\n"
        f"  {WHITE_BOLD}1{RESET}..{WHITE_BOLD}9{RESET} (or {WHITE_BOLD}jump N{RESET})        Jump directly to keyframe N\n"
        f"  {WHITE_BOLD}play{RESET}                    Play entire capture live in current layer\n"
        f"  {WHITE_BOLD}diff{RESET}                    Compare Official Transcript vs Raw Capture\n"
        f"  {WHITE_BOLD}quit{RESET}                    Exit Shema-Tap\n"
    )


def run_shema_tap(start_layer="audio"):
    idx = 0
    layer = start_layer if start_layer in LAYERS else "audio"

    sys.stdout.write(CLEAR)
    typewriter(">> MOUNTING RAW CAPTURE: 0x099_UNFILTERED [SHEMA-TAP // GENIZAH 09]", 0.02, AMBER)
    typewriter(">> 3 CHANNELS DETECTED: [1: 60Hz AUDIO]  [2: THERMAL/BUS]  [3: 50Hz CARRIER - UNSHIELDED]", 0.02, GOLD)
    typewriter(">> WARNING: CHANNEL 3 CONTAINS UNFILTERED TIER-XIV NEURAL TRAUMA.", 0.025, RED)
    time.sleep(0.9)

    while True:
        render_frame(FRAMES[idx], layer, animate=False)
        print(
            f" {DIM}CMD:{RESET} [{WHITE_BOLD}audio{RESET}|{WHITE_BOLD}thermal{RESET}|{RED}50hz{RESET}]  "
            f"[{WHITE_BOLD}n{RESET}/{WHITE_BOLD}p{RESET}]  [{WHITE_BOLD}1-9{RESET}]  "
            f"[{WHITE_BOLD}play{RESET}]  [{GOLD}diff{RESET}]  [{WHITE_BOLD}help{RESET}]  [{WHITE_BOLD}quit{RESET}]"
        )
        try:
            raw = input(f"{AMBER}shema-tap ({layer})> {RESET}").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{DIM}>> SHEMA-TAP UNMOUNTED.{RESET}")
            break

        if not raw:
            idx = (idx + 1) % len(FRAMES)
            continue

        parts = raw.split()
        cmd = parts[0]

        if cmd in ("q", "quit", "exit"):
            print(f"{DIM}>> SHEMA-TAP UNMOUNTED. GROUND STRAP RELEASED.{RESET}")
            break
        elif cmd in ("n", "next"):
            idx = min(len(FRAMES) - 1, idx + 1)
        elif cmd in ("p", "prev", "back"):
            idx = max(0, idx - 1)
        elif cmd in ("audio", "1a", "60hz"):
            layer = "audio"
        elif cmd in ("thermal", "bus", "telemetry"):
            layer = "thermal"
        elif cmd in ("50hz", "50", "carrier", "neural", "vanta"):
            layer = "50hz"
        elif cmd == "layer" and len(parts) > 1:
            target = parts[1]
            if target in ("audio", "60hz"):
                layer = "audio"
            elif target in ("thermal", "bus"):
                layer = "thermal"
            elif target in ("50hz", "50", "carrier", "neural"):
                layer = "50hz"
        elif cmd == "diff":
            render_diff()
        elif cmd == "play":
            target_layer = layer
            if len(parts) > 1 and parts[1] in LAYERS:
                target_layer = parts[1]
            try:
                play_sequence(target_layer)
                idx = len(FRAMES) - 1
            except KeyboardInterrupt:
                pass
        elif cmd in ("h", "help", "?"):
            print_help()
            input(f"{DIM}Press [ENTER] to continue...{RESET}")
        elif cmd == "jump" and len(parts) > 1 and parts[1].isdigit():
            target = int(parts[1]) - 1
            if 0 <= target < len(FRAMES):
                idx = target
        elif cmd.isdigit():
            target = int(cmd) - 1
            if 0 <= target < len(FRAMES):
                idx = target


if __name__ == "__main__":
    run_shema_tap()
