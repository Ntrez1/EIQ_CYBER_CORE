import os
import time
import subprocess

# ==========================================
# EIQ AUTO READER (Clipboard Monitor)
# ==========================================

def get_clipboard():
    """Mengambil teks dari clipboard Android"""
    try:
        # Menggunakan API Termux untuk mengambil isi clipboard
        result = subprocess.run(["termux-clipboard-get"], capture_output=True, text=True, timeout=2)
        return result.stdout.strip()
    except:
        return ""

def speak(text):
    """Membacakan teks dengan TTS"""
    if not text: return
    print(f"\n[🔊 MEMBACA]: {text[:50]}...")
    # Membersihkan teks dari format Markdown
    clean_text = text.replace("*", "").replace("#", "").replace("`", "").replace("_", " ")
    subprocess.Popen(["termux-tts-speak", clean_text])

def main():
    os.system('clear')
    print("=========================================")
    print("   EIQ AUTO READER [CLIPBOARD MONITOR]   ")
    print("   STATUS: MEMANTAU CLIPBOARD HP         ")
    print("=========================================")
    print("Cara Pakai:")
    print("1. Blok teks jawaban AI di aplikasi DeepSeek.")
    print("2. Tekan 'Copy' (Salin).")
    print("3. EIQ akan otomatis mendeteksi dan membacakannya.")
    print("\n(Tekan CTRL+C untuk berhenti)\n")

    last_text = ""

    while True:
        try:
            current_text = get_clipboard()
            
            # Jika ada teks baru di clipboard dan belum pernah dibaca
            if current_text and current_text != last_text:
                last_text = current_text
                speak(current_text)
                
            time.sleep(2) # Cek clipboard setiap 2 detik
            
        except KeyboardInterrupt:
            print("\n[!] Sistem dimatikan.")
            break
        except Exception as e:
            time.sleep(1)

if __name__ == "__main__":
    main()
