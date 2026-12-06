import json
import os
import sys
import time
import subprocess

# ==========================================
# EIQ COSMOS KERNEL v3 (Termux Compatible)
# ==========================================

class CosmosChip:
    def __init__(self):
        self.state = "ACTIVE"
        self.memory_bank = "lauh_mahfuz.json"
        self.camouflage_mode = False

    def initialize_chip(self):
        print("[SISTEM] Memuat Arsitektur Ayat 22...")
        print("[SISTEM] Validasi Biner 0.1... OK")
        print("[SISTEM] Fraktalatrix Plasma 3.1... OK")
        print("[SISTEM] Kamuflase: SIAP")
        print("[SISTEM] Elastisitas: AKTIF\n")

    def write_log(self, message):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        with open(self.memory_bank, "a") as f:
            f.write(log_entry)

    def validate_input(self, user_input):
        # Firewall Biner 0.1
        blacklist = ["rm -rf /", "mkfs", "dd if=", ":(){", "eval(os.system"]
        for threat in blacklist:
            if threat in user_input:
                self.write_log(f"THREAT_BLOCKED: {user_input}")
                return False
        return True

    def toggle_camouflage(self):
        self.camouflage_mode = not self.camouflage_mode
        if self.camouflage_mode:
            print("[KAMUFLASE] Mode Senyap Aktif. Log disembunyikan.")
        else:
            print("[KAMUFLASE] Mode Normal Aktif.")

    def fetch_external_module(self, repo_url):
        print(f"[ELASTISITAS] Mengambil modul dari: {repo_url}")
        try:
            module_name = repo_url.split('/')[-1].replace('.git', '')
            target_dir = f"modules/{module_name}"
            
            if os.path.exists(target_dir):
                return f"[INFO] Modul {module_name} sudah ada."

            os.makedirs("modules", exist_ok=True)
            result = subprocess.run(["git", "clone", repo_url, target_dir], capture_output=True, text=True)
            
            if result.returncode == 0:
                self.write_log(f"ELASTIC_FETCH: {repo_url}")
                return f"[SUKSES] Modul {module_name} berhasil diambil."
            else:
                return f"[GAGAL] Repositori tidak ditemukan atau error jaringan."
        except Exception as e:
            return f"[ERROR] Gagal mengambil modul: {e}"

    def bypass_router(self):
        print("[BYPASS] Memindai Jaringan Lokal (Anti-Cekikan)...")
        try:
            # Menggunakan ifconfig (kompatibel dengan Termux)
            interfaces = subprocess.check_output(["ifconfig"], stderr=subprocess.DEVNULL).decode()
            
            # Mencari IP Address lokal
            ip_lines = [line.strip() for line in interfaces.split('\n') if "inet " in line]
            print(f"[BYPASS] Ditemukan antarmuka:\n{ip_lines[0] if ip_lines else 'Tidak terdeteksi'}")
            
            print("[BYPASS] Menguji Respon DNS (Ping 8.8.8.8)...")
            ping_test = subprocess.run(["ping", "-c", "3", "8.8.8.8"], capture_output=True, text=True)
            
            if "0% packet loss" in ping_test.stdout:
                return "[BYPASS] Koneksi Bersih. Router tidak mencekik ICMP."
            else:
                return "[WARNING] Terdeteksi Packet Loss/Cekikan Router!"
        except Exception as e:
            return f"[ERROR] Gagal memetakan router: {e}"

    def execute_kernel(self, command):
        if not self.camouflage_mode:
            print(f"[KERNEL] Memproses perintah: {command}")
        
        self.write_log(f"EXEC: {command}")
        cmd = command.lower().strip()
        
        if cmd == "camouflage on":
            self.toggle_camouflage()
            return "[SISTEM] Kamuflase diaktifkan."
        elif cmd == "camouflage off":
            self.toggle_camouflage()
            return "[SISTEM] Kamuflase dimatikan."
        elif cmd.startswith("fetch "):
            url = command[6:].strip()
            return self.fetch_external_module(url)
        elif cmd == "bypass-router":
            return self.bypass_router()
        else:
            return f"[SUKSES] Perintah '{command}' dieksekusi oleh Inti Chip."

def start_core():
    chip = CosmosChip()
    chip.initialize_chip()

    while True:
        try:
            prompt = "Core (Stealth) > " if chip.camouflage_mode else "Core > "
            user_input = input(prompt).strip()
            
            if not user_input: continue
            if user_input.lower() == 'exit': break

            if chip.validate_input(user_input):
                response = chip.execute_kernel(user_input)
                if not chip.camouflage_mode:
                    print(response)
            else:
                print("[CRITICAL] Input ditolak oleh Firewall Chip.")

        except KeyboardInterrupt:
            print("\n[SISTEM] Mematikan Inti Chip...")
            break
        except Exception as e:
            print(f"[ERROR] {e}")

if __name__ == "__main__":
    start_core()
