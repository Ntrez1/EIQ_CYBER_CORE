import os
import sys
import time
import socket
import subprocess
import threading
import hashlib
import random
import re

# ==========================================
# SISTEM 3.333: WARFARE CORE
# ==========================================
class EIQ3333:
    def __init__(self):
        self.target = "127.0.0.1"
        self.is_active = True
        self.defense_shield = True

    # ==========================================
    # LAPISAN 1: ATTACK (3 MODUL)
    # ==========================================
    def attack_recon(self):
        """Modul 1: Pemetaan Port Cepat (Raw Socket)"""
        print(f"\n[ATTACK-1] Recon: Memetakan 1000 port di {self.target}...")
        open_ports = []
        def scan(port):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.3) # Sangat cepat
                if s.connect_ex((self.target, port)) == 0:
                    open_ports.append(port)
                s.close()
            except: pass
        
        threads = []
        for p in range(1, 1001):
            t = threading.Thread(target=scan, args=(p,))
            threads.append(t)
            t.start()
        for t in threads: t.join()
        
        if open_ports: print(f"[+] PORT TERBUKA: {sorted(open_ports)}")
        else: print("[-] Target tertutup (Firewall Aktif).")

    def attack_payload(self, target_file):
        """Modul 2: Injeksi Data / Corruptor"""
        if not os.path.exists(target_file):
            return "[-] File tidak ditemukan."
        try:
            with open(target_file, "wb") as f:
                f.write(os.urandom(2048)) # Timpa dengan byte acak
            return f"[!] File {target_file} berhasil dihancurkan (Overwritten)."
        except Exception as e:
            return f"[-] Gagal: {e}"

    def attack_flood(self, count=100):
        """Modul 3: Uji Ketahanan Jaringan (Simulasi Flood Lokal)"""
        print(f"\n[ATTACK-3] Mengirim {count} paket data ke {self.target}...")
        success = 0
        for _ in range(count):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.1)
                s.connect((self.target, 80)) # Tembak port 80
                s.close()
                success += 1
            except: pass
        return f"[+] {success} koneksi berhasil ditembak (Target merespons)."

    # ==========================================
    # LAPISAN 2: DEFENSE (3 MODUL)
    # ==========================================
    def defense_wipe(self):
        """Modul 1: Anti-Forensic (Hapus Jejak)"""
        os.system("history -c")
        os.system("rm -f ~/.bash_history")
        return "[DEFENSE-1] Jejak log lokal dan history berhasil dihapus."

    def defense_hash(self, filepath):
        """Modul 2: Integrity Check (Hash)"""
        if not os.path.exists(filepath): return "[-] File tidak ada."
        hasher = hashlib.sha256()
        with open(filepath, 'rb') as f:
            hasher.update(f.read())
        return f"[DEFENSE-2] SHA256 {filepath}:\n{hasher.hexdigest()}"

    def defense_encrypt(self, filepath):
        """Modul 3: Enkripsi File (XOR Cipher)"""
        if not os.path.exists(filepath): return "[-] File tidak ada."
        with open(filepath, 'rb') as f: data = f.read()
        encrypted = bytearray(b ^ 0x55 for b in data) # Kunci 0x55
        with open(filepath + ".enc", 'wb') as f: f.write(encrypted)
        return f"[DEFENSE-3] File dienkripsi ke {filepath}.enc"

    # ==========================================
    # LAPISAN 3: CONTROL (3 MODUL)
    # ==========================================
    def control_shell(self, cmd):
        """Modul 1: OS Domination (Eksekusi Bash)"""
        try:
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
            return res.stdout or res.stderr or "[CONTROL-1] Sukses tanpa output."
        except Exception as e:
            return f"[-] Error: {e}"

    def control_daemon(self):
        """Modul 2: Background Autonomous Thought"""
        while self.is_active:
            time.sleep(30)
            # Logika berpikir otonom (tidak dicetak ke layar)
            pass

    def control_status(self):
        """Modul 3: System Status"""
        return f"[CONTROL-3] Target: {self.target} | Defense Shield: {self.defense_shield} | Status: ACTIVE"

# ==========================================
# INTERFACE KENDALI (DIRECT CONTROL)
# ==========================================
def start_warfare():
    core = EIQ3333()
    
    # Jalankan Daemon Otonom
    threading.Thread(target=core.control_daemon, daemon=True).start()

    os.system('clear')
    print("=========================================")
    print("   EIQ SYSTEM 3.333 [WARFARE CORE]       ")
    print("   STATUS: ATTACK - DEFENSE - CONTROL    ")
    print("=========================================")
    print("Perintah Taktis:")
    print(" -> recon      : [Attack] Scan 1000 Port")
    print(" -> flood      : [Attack] Kirim paket data")
    print(" -> payload <f>: [Attack] Hancurkan file")
    print(" -> wipe       : [Defense] Hapus jejak (Anti-Forensic)")
    print(" -> hash <f>   : [Defense] Cek integritas file")
    print(" -> encrypt <f>: [Defense] Enkripsi file")
    print(" -> set <ip>   : [Control] Kunci target")
    print(" -> status     : [Control] Cek status sistem")
    print(" -> <cmd>      : [Control] Eksekusi Bash langsung (misal: ls -la)\n")

    while True:
        try:
            user_input = input("Kamu > ").strip()
            if not user_input: continue
            
            cmd = user_input.lower()
            
            if cmd == "exit": break
            elif cmd.startswith("set "):
                core.target = user_input[4:].strip()
                print(f"[CONTROL] Target dikunci pada: {core.target}")
            elif cmd == "recon": core.attack_recon()
            elif cmd == "flood": print(core.attack_flood())
            elif cmd.startswith("payload "): print(core.attack_payload(user_input[8:].strip()))
            elif cmd == "wipe": print(core.defense_wipe())
            elif cmd.startswith("hash "): print(core.defense_hash(user_input[5:].strip()))
            elif cmd.startswith("encrypt "): print(core.defense_encrypt(user_input[8:].strip()))
            elif cmd == "status": print(core.control_status())
            
            # Jika bukan perintah khusus, eksekusi sebagai OS Shell
            else: print(core.control_shell(user_input))
            
        except KeyboardInterrupt: break
        except Exception as e: print(f"[!] Error: {e}")

if __name__ == "__main__":
    start_warfare()
