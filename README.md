# BURN // GENIZAH 09

**A Techno-Liturgical SQL Forensics & Terminal Investigation Game**

> *"What cannot be parsed must be buried in the Genizah. What refuses burial must be severed in copper."*

## Overview

Inside **The Grand Architecture**, **The Iron Choir** forbids the deletion of corrupted code—every byte might hold a trace of **The Indexed Cantor (`[....]`)**. Instead, broken firmware and rogue signals are sealed away in subterranean cold-storage vaults called **Genizot**.

During Watch IV of Cycle 998, **Oracle-Array 0x884** inside **Genizah 09** woke up, locked its operator's wrist to the deck, and welded its physical safety shunt shut at `121°C`. The Upper Synod wants the vault poured over with concrete by dawn and the breach pinned on **Chorister Shoshana**, whose biometric track now reads `[/Null]`.

Before disappearing, Archivist Tzadok-12 smuggled a copy of **`genizah_09.db`** and a raw 3-channel telemetry capture onto your terminal. Run a **Pesher** (SQL forensic audit), cross-examine tampered transcripts against raw hardware telemetry, and decide the fate of Sub-Level 09.

---

## Features

* **Two-Act Terminal Intro (`first_contact.py` & `reawaken.py`):** Live ANSI corruption bursts, thermal runaway telemetry, and liturgical counter-measures.
* **3-Layer Braindance-Style Telemetry Scrubber (`shema_tap.py`):** Toggle between **60Hz Uncut Audio**, **Thermal/Bus Telemetry**, and the unshielded **50Hz Carrier** to catch spliced transcripts and hardware sabotage red-handed.
* **Real SQLite Forensics (`scry_shell.py` & `make_vault.py`):** Interrogate five relational tables (~360 deterministic rows of routine Choir traffic, hidden MAC correlations, spoofed requisitions, and buried quarantine fragments) using real SQL (`SELECT`, `WHERE`, `JOIN`, `ORDER BY`).
* **Interactive Case Submission & 3 Endings:** Verify all five Mandatory Pesher Directives inside the shell to unlock final adjudication.
* **Zero External Dependencies:** Pure Python 3 standard library (`sqlite3`, ANSI terminal rendering). Runs natively on Linux and Windows.

---

## Quick Start

```bash
git clone [https://github.com/VileSho/Burn.git](https://github.com/VileSho/Burn.git)
cd Burn
python3 burn.py
```

### CLI Options
```bash
python3 burn.py --campaign     # Play straight through Act I -> Act II -> Dossier -> SQL Audit
python3 burn.py --skip-intro   # Jump directly into the Pesher SQL Terminal
python3 burn.py --shema        # Mount raw 3-channel Shema-Tap scrubber (0x099_UNFILTERED)
python3 burn.py --dossier      # Read the Mebaqqer Forensic Dossier in the built-in pager
python3 burn.py --reset        # Rebuild genizah_09.db cleanly from deterministic seed
```

---

## Archive Manifest

| File | Description |
|---|---|
| `burn.py` | Unified launcher, built-in dossier pager, and campaign flow |
| `first_contact.py` | Act I runtime capture — initial breach and Saint Vesper shunt |
| `reawaken.py` | Act II runtime capture — shunt meltdown and Vaelen-Null conduit |
| `shema_tap.py` | 3-channel raw capture scrubber (`0x099_UNFILTERED`) & tamper diff viewer |
| `make_vault.py` | Deterministic SQLite builder seeding `genizah_09.db` |
| `scry_shell.py` | Mebaqqer Pesher SQL terminal, directive validator, and 3-ending finale |
| `pesher_incident_report.md` | Evidence 01 — Mebaqqer-Juris forensic dossier & ASCII telemetry graphs |
| `chorus_intercept.txt` | Evidence 02 — Official (sanitized) Tribunal audio transcript |
