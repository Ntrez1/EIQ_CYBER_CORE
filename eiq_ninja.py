import os
import sys
import time
import socket
import subprocess

class NinjaScanner:
    def __init__(self):
        self.target = "127.0.0.1"
        self.timeout = 3.0

    def stealth_scan(self):
        print(f"\n[NINJA] Memindai target: {self.target} secara senyap...")
        ports = [21, 22, 80, 443, 8080, 8443, 3306]
        open_ports = []

        for port in ports:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(self.timeout)
                
                print(f"[*] Mengecek port {port}...", end="", flush=True)
                result = s.connect_ex((self.target, port))
                s.close()

                if result == 0:
                    print(f" TERBUKA [+]")
                    open_ports.append(port)
                else:
                    print(f" Tertutup [-]")
                
                time.sleep(1) # Jeda agar proxy tidak kewalahan

            except Exception as e:
                print(f" Error: {e}")

        if open_ports:
            print(f"\n[NINJA] Target Terbuka di Port: {open_ports}")
        else:
            print("\n[NINJA] Target tertutup rapat (Firewall Aktif).")

    def execute_os(self, cmd):
        print(f"\n[NINJA] Eksekusi OS: {cmd}")
        try:
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
            return res.stdout or res.stderr
        except Exception as e:
            return f"[-] Error: {e}"

def start_ninja():
    ninja = NinjaScanner()
    os.system('clear')
    print("=========================================")
    print("       EIQ NINJA [STEALTH MODE]          ")
    print("       STATUS: READY FOR INFILTRATION    ")
    print("=========================================")
    print("Perintah: set <ip>, scan, <cmd> (Bash)\n")

    while True:
        try:
            user_input = input("Ninja > ").strip()
            if not user_input: continue
            
            cmd = user_input.lower()
            
            if cmd == "exit": break
            elif cmd.startswith("set "):
                ninja.target = user_input[4:].strip()
                print(f"[*] Target dikunci ke: {ninja.target}")
            elif cmd == "scan":
                ninja.stealth_scan()
            else:
                print(ninja.execute_os(user_input))
                
        except KeyboardInterrupt:
            print("\n[!] Operasi dibatalkan.")
            break
        except Exception as e:
            print(f"[!] Error: {e}")

if __name__ == "__main__":
    start_ninja()
