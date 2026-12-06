import os
import subprocess
import shutil

def print_banner():
    os.system('clear')
    print("=========================================")
    print("   EIQ WAR LOCK [SYSTEM HARDENING]       ")
    print("   STATUS: PURGING ANOMALIES             ")
    print("=========================================\n")

def purge_files():
    print("[*] Membersihkan file sisa eksperimen...")
    files_to_delete = [
        "wgcf", "wgcf-profile.conf", "wireproxy.conf", 
        "warp-plus", "warp_gen.py", "proxy_hunter.py"
    ]
    
    for file in files_to_delete:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(f"[-] Dihapus: {file}")
            except Exception as e:
                print(f"[!] Gagal menghapus {file}: {e}")
        else:
            print(f"[ ] Tidak ditemukan: {file}")

    # Hapus folder wgcf jika ada
    if os.path.exists("wgcf"):
        try:
            shutil.rmtree("wgcf")
            print("[-] Folder 'wgcf' dihapus.")
        except:
            print("[!] Gagal menghapus folder wgcf.")

def kill_zombie_processes():
    print("\n[*] Mematikan proses zombie (Tor/Proxy)...")
    # Mematikan Orbot, wireproxy, dan python proxy_hunter secara paksa
    processes = ["orbot", "wireproxy", "proxy_hunter"]
    for proc in processes:
        subprocess.run(f"pkill -f {proc}", shell=True, stderr=subprocess.DEVNULL)
    print("[+] Proses background dibersihkan.")

def wipe_traces():
    print("\n[*] Menghapus history terminal (Anti-Forensic)...")
    subprocess.run("rm -f ~/.bash_history", shell=True)
    subprocess.run("history -c", shell=True)
    print("[+] Jejak lokal dihapus.")

def reset_proxychains():
    print("\n[*] Mereset konfigurasi proxy ke default (Aman)...")
    conf_path = "/data/data/com.termux/files/usr/etc/proxychains.conf"
    
    if not os.path.exists(conf_path):
        print("[!] File proxychains.conf tidak ditemukan.")
        return

    try:
        with open(conf_path, "r") as f:
            lines = f.readlines()
            
        with open(conf_path, "w") as f:
            for line in lines:
                # Kembalikan ke localhost (port default) jika baris adalah socks5
                if line.strip().startswith("socks5"):
                    f.write("socks5 127.0.0.1 9050\n")
                else:
                    f.write(line)
        print("[+] proxychains.conf dikunci ke localhost (Aman).")
    except Exception as e:
        print(f"[!] Gagal mereset proxy: {e}")

def main():
    print_banner()
    kill_zombie_processes()
    purge_files()
    wipe_traces()
    reset_proxychains()
    
    print("\n=========================================")
    print("   WAR LOCK SELESAI. SISTEM AMAN.        ")
    print("=========================================")

if __name__ == "__main__":
    main()
