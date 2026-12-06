import os
import subprocess
import speech_recognition as sr
import requests
import json
import time

# ==========================================
# EIQ AI VOICE (API + TTS)
# ==========================================

# GANTI DENGAN API KEY KAMU (Bisa dari DeepSeek/OpenRouter/OpenAI)
API_KEY = "MASUKKAN_API_KEY_KAMU_DISINI" 
API_URL = "https://api.deepseek.com/v1/chat/completions" # Atau URL OpenRouter
MODEL = "deepseek-chat"

class EIQVoiceAI:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.language = "id-ID"

    def speak(self, text):
        print(f"🤖 EIQ: {text}")
        clean_text = text.replace("'", "").replace('"', '')
        subprocess.Popen(["termux-tts-speak", clean_text])

    def listen(self):
        print("\n🎤 Mendengarkan...")
        os.system("rm -f input.m4a input.wav") # Bersihkan file lama
        
        try:
            subprocess.run(
                ["termux-microphone-record", "-f", "input.m4a", "-l", "8"], 
                stderr=subprocess.DEVNULL, timeout=10
            )
        except: pass

        print("⚙️ Memproses suara...")
        os.system("ffmpeg -y -i input.m4a input.wav 2>/dev/null")
        
        if not os.path.exists("input.wav"): return ""

        try:
            with sr.AudioFile("input.wav") as source:
                audio_data = self.recognizer.record(source)
            text = self.recognizer.recognize_google(audio_data, language=self.language)
            print(f"👤 Kamu: {text}")
            return text
        except:
            return ""

    def ask_ai(self, prompt):
        """Mengirim teks ke API AI"""
        if "MASUKKAN_API_KEY" in API_KEY:
            return "API Key belum dimasukkan, Tuan. Silakan edit file dan masukkan API Key Anda."
        
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        data = {
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        
        try:
            print("[*] Menghubungi AI...")
            response = requests.post(API_URL, headers=headers, json=data, timeout=15)
            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            else:
                return f"Error API: {response.status_code}"
        except Exception as e:
            return f"Gagal terhubung ke AI: {e}"

    def run(self):
        os.system('clear')
        print("=========================================")
        print("   EIQ AI VOICE (API + TTS) AKTIF        ")
        print("=========================================")
        self.speak("Sistem AI Voice aktif. Silakan bicara.")
        
        while True:
            user_input = self.listen()
            if user_input:
                if "berhenti" in user_input.lower():
                    self.speak("Sistem dimatikan. Sampai jumpa.")
                    break
                    
                # Tanya AI
                jawaban_ai = self.ask_ai(user_input)
                # Bacakan Jawaban AI
                self.speak(jawaban_ai)
            time.sleep(0.5)

if __name__ == "__main__":
    eiq = EIQVoiceAI()
    eiq.run()

