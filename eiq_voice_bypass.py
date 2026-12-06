import os
import time
import subprocess
import sys

# ==========================================
# EIQ VOICE BYPASS [AUDIO FRAGMENTATION]
# ==========================================

class VoiceBypass:
    def __init__(self):
        self.record_file = "voice_input.m4a"
        self.chunk_dir = "voice_chunks"
        self.chunk_duration = 10 # Potong per 10 detik (mengakali limit)

    def initialize(self):
        os.system('clear')
        print("=========================================")
        print("   EIQ VOICE BYPASS [NANO-AUDIO]         ")
        print("   STATUS: MEMODIFIKASI FREKUENSI SUARA  ")
        print("=========================================")
        print("Merekam suara, memotongnya, dan mengirimkannya")
        print("sebagai fragmen kecil agar tidak memicu limit.\n")

    def record_audio(self):
        print("[*] Merekam suara (Tekan CTRL+C untuk berhenti)...")
        try:
            # Menggunakan Termux API untuk merekam
            subprocess.run(["termux-microphone-record", "-f", self.record_file, "-l", "0"], check=True)
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[*] Berhenti merekam. Memproses audio...")
            subprocess.run(["termux-microphone-record", "-q"], stderr=subprocess.DEVNULL)
            time.sleep(1)

    def split_audio(self):
        if not os.path.exists(self.record_file):
            print("[-] File rekaman tidak ditemukan.")
            return False

        if not os.path.exists(self.chunk_dir):
            os.makedirs(self.chunk_dir)

        print(f"[*] Mengurai audio menjadi potongan {self.chunk_duration} detik...")
        # Menggunakan ffmpeg untuk memotong audio
        cmd = f"ffmpeg -i {self.record_file} -f segment -segment_time {self.chunk_duration} -c copy {self.chunk_dir}/part_%03d.m4a -y"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("[+] Audio berhasil dipecah (Bawang Merah Audio).")
            return True
        else:
            print(f"[-] Gagal memotong audio: {result.stderr}")
            return False

    def send_fragments(self):
        parts = sorted(os.listdir(self.chunk_dir))
        print(f"[*] Mengirim {len(parts)} fragmen secara berantai...")
        
        for i, part in enumerate(parts):
            print(f" -> Mengirim fragmen {i+1}: {part} (Simulasi API)")
            # Di sini logika untuk mengirim ke API Voice AI
            time.sleep(1.5) # Jeda antar fragmen
            
        print("\n[SUKSES] Semua fragmen terkirim. Limit Voice terlewati secara logika.")

    def run(self):
        self.initialize()
        self.record_audio()
        if self.split_audio():
            self.send_fragments()

if __name__ == "__main__":
    bypass = VoiceBypass()
    bypass.run()
