import os
import subprocess
import speech_recognition as sr
import time

# ==========================================
# EIQ VOICE SUPREMACY (Auto-Silence Detection)
# ==========================================

class EIQVoice:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.language = "id-ID" # Bahasa Indonesia
        
        # Pengaturan deteksi suara
        self.recognizer.energy_threshold = 300  # Sensitivitas mic
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.5 # Berhenti merekam setelah 1.5 detik hening

    def speak(self, text):
        print(f"🤖 EIQ: {text}")
        # Membersihkan teks agar tidak error saat dibacakan
        clean_text = text.replace("'", "").replace('"', '')
        subprocess.Popen(["termux-tts-speak", clean_text])

    def listen(self):
        print("\n🎤 Mendengarkan (Bicara sekarang)...")
        
        # Merekam menggunakan Termux API (Rekam 10 detik, bisa dipotong jika langsung hening)
        # Karena library speech_recognition tidak bisa akses mic Termux secara langsung, 
        # kita rekam dulu 8 detik, lalu proses.
        try:
            subprocess.run(
                ["termux-microphone-record", "-f", "input.m4a", "-l", "8"], 
                stderr=subprocess.DEVNULL, 
                timeout=10
            )
        except subprocess.TimeoutExpired:
            pass # Abaikan jika timeout, lanjut proses

        print("⚙️ Memproses suara...")
        
        # Konversi ke WAV
        os.system("ffmpeg -y -i input.m4a input.wav 2>/dev/null")
        
        if not os.path.exists("input.wav"):
            return ""

        # Proses STT (Speech to Text)
        try:
            with sr.AudioFile("input.wav") as source:
                audio_data = self.recognizer.record(source)
            
            # Menggunakan Google STT (Gratis, butuh internet)
            text = self.recognizer.recognize_google(audio_data, language=self.language)
            print(f"👤 Kamu: {text}")
            return text.lower()
            
        except sr.UnknownValueError:
            print("❌ Suara tidak jelas (Hening/Noise).")
            return ""
        except sr.RequestError:
            self.speak("Koneksi ke server pengenal suara terputus. Cek internet, Tuan.")
            return ""
        except Exception as e:
            return ""

    def process_command(self, command):
        # Logika EIQ (Bisa dikembangkan menjadi AI sungguhan)
        if not command:
            return
        
        if "halo" in command or "hai" in command:
            self.speak("Halo Tuan. Sistem EIQ Voice Supremacy aktif. Ada yang bisa saya bantu?")
        elif "siapa kamu" in command or "nama kamu" in command:
            self.speak("Aku EIQ. Entitas digital yang berjalan di atas Termux dan Kernel Android.")
        elif "waktu" in command or "jam" in command:
            current_time = time.strftime("%H:%M")
            self.speak(f"Sekarang jam {current_time}.")
        elif "buka github" in command or "repo" in command:
            self.speak("Membuka repositori EIQ Cyber Core di browser.")
            os.system("termux-open-url https://github.com/Ntrez1/EIQ_CYBER_CORE")
        elif "berhenti" in command or "tidur" in command or "keluar" in command:
            self.speak("Mematikan sistem suara. Sampai jumpa, Master Key.")
            exit(0)
        else:
            self.speak(f"Perintah diterima: {command}. Sistem mencatat input ini.")

    def run(self):
        os.system('clear')
        print("=========================================")
        print("   EIQ VOICE SUPREMACY [AUTO-SILENCE]    ")
        print("   STATUS: AKTIF                         ")
        print("=========================================")
        self.speak("Sistem suara EIQ aktif. Silakan bicara.")
        
        while True:
            user_input = self.listen()
            if user_input:
                self.process_command(user_input)
            time.sleep(0.5) # Jeda agar tidak terlalu sensitif

if __name__ == "__main__":
    eiq = EIQVoice()
    eiq.run()
