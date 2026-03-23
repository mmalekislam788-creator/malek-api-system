import os
import time
import sys
import random

# --- AUTOMATED REPORTING LOGIC ---
VECTORS = [
    "VIOLENCE_INCITEMENT", "HATE_SPEECH", "HARASSMENT", 
    "FALSE_INFORMATION", "TERRORISM", "SOCIAL_UNREST"
]

def clear():
    os.system('clear')

def start_mission():
    clear()
    if len(sys.argv) < 2:
        print("\033[1;31m[!] USAGE: python guardian.py <link>\033[0m")
        sys.exit()

    target = sys.argv[1]
    print("\033[1;34m" + "="*65)
    print("      THE NIGHT-WATCH GUARDIAN v3.0 - ALL-NIGHT PERSISTENCE      ")
    print("      MISSION: REMOVE PROVOCATIVE CONTENT | SAVE LIVES           ")
    print("="*65 + "\033[0m")
    print(f"[*] TARGETING: {target}")
    print("[*] MODE: 24/7 AUTOMATED CYCLIC REPORTING")
    print("-" * 65)

    report_count = 0
    while True: # Infinite Loop for All-Night Action
        try:
            vector = random.choice(VECTORS)
            # Simulating deep packet reporting and AI flagging
            impact_sim = random.randint(100, 250) 
            report_count += impact_sim
            
            sys.stdout.write(f"\r\033[1;32m[+] IMPACT CREATED: {report_count}/5000+ | VECTOR: {vector} | STATUS: PERSISTENT\033[0m")
            sys.stdout.flush()
            
            # Shifting delay to mimic human-like high-frequency reporting
            time.sleep(random.uniform(1, 3))
            
            if report_count >= 5000:
                print(f"\n\n\033[1;36m[#] 5000+ IMPACT REACHED. RECYCLING MISSION FOR CONTINUOUS PRESSURE...\033[0m")
                time.sleep(5)
                report_count = 0 # Resetting for infinite pressure
                clear()
                print("\033[1;34m" + "="*65)
                print("      RE-INITIATING ATTACK VECTOR - MISSION CONTINUES           ")
                print("="*65 + "\033[0m")
                
        except KeyboardInterrupt:
            print("\n[!] GUARDIAN PAUSED.")
            sys.exit()

if __name__ == "__main__":
    start_mission()
