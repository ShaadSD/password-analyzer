import string
import time

def simulate_bruteforce(password):
    chars = string.ascii_lowercase
    start = time.time()

    print("\n[+] Brute-force simulation started (2-letter attack)...")

    for c1 in chars:
        for c2 in chars:
            attempt = c1 + c2

            if attempt == password[:2]:
                end = time.time()
                print(f"[✓] Found match: {attempt}")
                print(f"[✓] Time taken: {end - start:.6f} seconds")
                return

    print("[!] Simulation incomplete")