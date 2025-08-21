import pygame
import keyboard
import os
import shutil
import tkinter as tk
from tkinter import filedialog, simpledialog
from collections import defaultdict

# -----------------------------
# Pygame mixer başlat, VB-Cable yönlendirme
# -----------------------------
pygame.mixer.init(devicename="CABLE Input (VB-Audio Virtual Cable)")

# -----------------------------
# Sesler için dictionary
sesler = defaultdict(list)    # tuş: [pygame.Sound, ...]
kisalorlar = {}               # dosya_adi: tuş adı
sira_index = {}               # tuş: hangi ses sırada
ses_caliyor = False           # global flag: ses çalıyor mu

# -----------------------------
# Ses klasörü
ses_klasoru = r"C:\Users\HP\Desktop\soundpad\Sound"
os.makedirs(ses_klasoru, exist_ok=True)

# -----------------------------
# Sesleri yükle
def sesleri_yukle():
    global sesler
    sesler.clear()
    for dosya in os.listdir(ses_klasoru):
        if dosya.lower().endswith((".wav", ".ogg")):
            yol = os.path.join(ses_klasoru, dosya)
            tuş = kısayol_ata(dosya)
            if tuş:
                sesler[tuş].append(pygame.mixer.Sound(yol))
                sira_index[tuş] = 0
                print(f"{dosya} dosyası {tuş} tuşuna atandı.")

# -----------------------------
# Kısayol atama
def kısayol_ata(dosya_adi):
    root = tk.Tk()
    root.withdraw()
    tuş = simpledialog.askstring("Kısayol Atama", f"{dosya_adi} için tuş girin (örn: F1, a, b):")
    root.destroy()
    if tuş:
        kisalorlar[dosya_adi] = tuş
        return tuş
    return None

# -----------------------------
# Ses çalma fonksiyonu (tek seferde bir ses)
def play_sound(tus):
    global ses_caliyor
    if ses_caliyor:
        print("Başka bir ses çalıyor, yeni ses başlamıyor.")
        return

    if tus in sesler and sesler[tus]:
        index = sira_index.get(tus, 0)
        ses = sesler[tus][index]
        ses_caliyor = True
        ses.play()
        sira_index[tus] = (index + 1) % len(sesler[tus])
        print(f"{tus} tuşuna basıldı, {index+1}. ses çalıyor...")
        if status_label:
            status_label.config(text=f"{tus} tuşuna basıldı, {index+1}. ses çalıyor...")

        # Sesin süresi kadar tkinter ile flag sıfırlama
        duration_ms = int(ses.get_length() * 1000)
        root.after(duration_ms, lambda: reset_flag())

def reset_flag():
    global ses_caliyor
    ses_caliyor = False
    if status_label:
        status_label.config(text="Durum: Hazır")

# -----------------------------
# Örnek manuel ses oynatma
def manuel_ses_oynat():
    yol = r"C:\Users\HP\Desktop\soundpad\Sound\2025-08-20-21-10-37.wav"
    if os.path.exists(yol):
        global ses_caliyor
        if ses_caliyor:
            print(f"{os.path.basename(yol)} çalıyor, tekrar çalmıyor.")
            return

        ses = pygame.mixer.Sound(yol)
        ses_caliyor = True
        ses.play()
        duration_ms = int(ses.get_length() * 1000)
        root.after(duration_ms, lambda: reset_flag())
        print(f"Manuel olarak {os.path.basename(yol)} çalındı.")
        if status_label:
            status_label.config(text=f"Manuel olarak {os.path.basename(yol)} çalındı.")
    else:
        print(f"{yol} bulunamadı!")

# -----------------------------
# Tüm sesleri durdur
def durdur():
    global ses_caliyor
    pygame.mixer.stop()
    ses_caliyor = False
    if status_label:
        status_label.config(text="Tüm sesler durduruldu.")

# -----------------------------
# Kısayol tuşlarını ekle
def tuslari_ekle():
    for dosya, tuş in kisalorlar.items():
        keyboard.add_hotkey(tuş, lambda t=tuş: play_sound(t))

# -----------------------------
# Tkinter arayüz
def arayuz():
    global status_label, root
    root = tk.Tk()
    root.title("Soundpad Full Deluxe")
    root.geometry("400x450")

    def ses_ekle():
        dosya_yolu = filedialog.askopenfilename(filetypes=[("Ses Dosyaları", "*.wav *.ogg")])
        if dosya_yolu:
            dosya_adi = os.path.basename(dosya_yolu)
            hedef = os.path.join(ses_klasoru, dosya_adi)
            if not os.path.exists(hedef):
                shutil.copy(dosya_yolu, hedef)
            tuş = kısayol_ata(dosya_adi)
            if tuş:
                ses_obj = pygame.mixer.Sound(hedef)
                sesler[tuş].append(ses_obj)
                sira_index[tuş] = 0
                kisalorlar[dosya_adi] = tuş
                tuslari_ekle()
                print(f"{dosya_adi} eklendi ve {tuş} tuşuna atandı.")

    tk.Button(root, text="Ses Ekle", command=ses_ekle, width=20, height=2).pack(pady=10)
    tk.Button(root, text="Sesleri Güncelle", command=lambda: [sesleri_yukle(), tuslari_ekle()], width=20, height=2).pack(pady=10)
    tk.Button(root, text="Tüm Sesleri Durdur", command=durdur, width=20, height=2).pack(pady=10)
    tk.Button(root, text="Manuel Ses Oynat", command=manuel_ses_oynat, width=20, height=2).pack(pady=10)
    tk.Button(root, text="Çıkış", command=root.destroy, width=20, height=2).pack(pady=10)

    status_label = tk.Label(root, text="Durum: Hazır", fg="blue")
    status_label.pack(pady=10)

    root.mainloop()

# -----------------------------
# Başlat
status_label = None
sesleri_yukle()
tuslari_ekle()
arayuz()
