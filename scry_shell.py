import sqlite3

GREEN = "\033[92m"
AMBER = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

def print_table(headers, rows):
    if not rows:
        print(f"{AMBER}[!] Query returned 0 rows.{RESET}\n")
        return

    # Calculate max width for each column so borders line up
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(val)))

    divider = "+" + "+".join("-" * (w + 2) for w in col_widths) + "+"
    header_row = "|" + "|".join(f" {CYAN}{h.ljust(col_widths[i])}{RESET} " for i, h in enumerate(headers)) + "|"

    print(divider)
    print(header_row)
    print(divider)
    for row in rows:
        formatted = "|" + "|".join(f" {str(val).ljust(col_widths[i])} " for i, val in enumerate(row)) + "|"
        print(formatted)
    print(divider)
    print(f"{GREEN}[+] {len(rows)} row(s) returned.{RESET}\n")

def main():
    conn = sqlite3.connect("db_forensics/vault.db")
    cur = conn.cursor()

    print(f"{GREEN}=== CANTICLE IV // NOOSPHERIC SQL SCRYER ==={RESET}")
    print("Tables: operatives (emp_id, handle, sector, clearance)")
    print("        access_logs (log_id, emp_id, node_name, action, timestamp)")
    print("Type 'exit' to close window.\n")

    while True:
        try:
            query = input(f"{AMBER}SQL> {RESET}").strip()
            if query.lower() in ("exit", "quit"):
                break
            if not query:
                continue

            cur.execute(query)
            if cur.description:  # Query returned rows (SELECT)
                headers = [col[0] for col in cur.description]
                rows = cur.fetchall()
                print_table(headers, rows)
            else:
                conn.commit()
                print(f"{GREEN}[+] Command executed.{RESET}\n")
        except sqlite3.Error as err:
            print(f"{RED}[SQL ERROR] {err}{RESET}\n")

    conn.close()

if __name__ == "__main__":
    main()
