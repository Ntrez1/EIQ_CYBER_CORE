import os
import sys
import subprocess

class NetArsenal:
    def __init__(self):
        self.target = ""
        self.timeout = 10

    def initialize(self):
        os.system('clear')
        print("=========================================")
        print("   EIQ NET ARSENAL [API INTERCEPTOR]     ")
        print("   STATUS: READY TO STRIKE               ")
        print("=========================================")
        print("Perintah:")
        print(" -> set <url>   : Kunci target URL")
        print(" -> get         : Tembak target HTTP GET")
        print(" -> post <json> : Tembak target HTTP POST")
        print(" -> scan-ports  : Pindai port host target")
        print(" -> exit        : Keluar\n")

    def set_target(self, url):
        self.target = url
        print(f"[*] Target dikunci: {self.target}")

    def test_get(self):
        if not self.target:
            print("[-] Target belum di-set. Gunakan 'set <url>'")
            return
        print(f"[*] Menembak {self.target} (GET)...")
        cmd = f"curl -s -w '\\nHTTP_CODE:%{{http_code}}' -X GET '{self.target}' -H 'User-Agent: DANA/1.0 (Android)' -H 'Accept: application/json' --max-time {self.timeout}"
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            print("\n[=== RESPON SERVER ===]")
            print(result.stdout)
            print("[=====================]\n")
        except Exception as e:
            print(f"[-] Error: {e}")

    def test_post(self, payload):
        if not self.target:
            print("[-] Target belum di-set. Gunakan 'set <url>'")
            return
        print(f"[*] Menembak {self.target} (POST)...")
        cmd = f"curl -s -w '\\nHTTP_CODE:%{{http_code}}' -X POST '{self.target}' -H 'User-Agent: DANA/1.0 (Android)' -H 'Content-Type: application/json' -d '{payload}' --max-time {self.timeout}"
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            print("\n[=== RESPON SERVER ===]")
            print(result.stdout)
            print("[=====================]\n")
        except Exception as e:
            print(f"[-] Error: {e}")

    def scan_ports(self):
        if not self.target:
            print("[-] Target belum di-set.")
            return
        host = self.target.replace("https://", "").replace("http://", "").split("/")[0]
        print(f"[*] Memindai port umum di {host}...")
        ports = [80, 443, 8080, 8443]
        for port in ports:
            print(f"[*] Mengecek port {port}...", end="", flush=True)
            cmd = f"timeout 2 bash -c '</dev/tcp/{host}/{port}' 2>/dev/null && echo 'OPEN'"
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if "OPEN" in result.stdout:
                print(" [+] TERBUKA")
            else:
                print(" [-] Tertutup")

def main():
    arsenal = NetArsenal()
    arsenal.initialize()

    while True:
        try:
            cmd = input("Arsenal > ").strip()
            if not cmd: continue
            
            cmd_lower = cmd.lower()
            
            if cmd_lower == "exit":
                break
            elif cmd_lower.startswith("set "):
                arsenal.set_target(cmd[4:].strip())
            elif cmd_lower == "get":
                arsenal.test_get()
            elif cmd_lower.startswith("post "):
                payload = cmd[5:].strip()
                arsenal.test_post(payload)
            elif cmd_lower == "scan-ports":
                arsenal.scan_ports()
            else:
                print("[-] Perintah tidak valid.")
                
        except KeyboardInterrupt:
            print("\n[!] Operasi dibatalkan.")
            break
        except Exception as e:
            print(f"[!] Error: {e}")

if __name__ == "__main__":
    main()
