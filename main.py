import tkinter as tk
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os

# ===== GLOBALNE =====
DOWNLOAD_DIR = os.path.expanduser("~\\Pobrane")  # domyślny folder
COOKIES_FILE = "cookies.txt"  # Opcjonalnie – cookies z Chrome

# ===== FUNKCJE =====
def choose_folder():
    global DOWNLOAD_DIR
    folder = filedialog.askdirectory(title="Wybierz folder zapisu")
    if folder:
        DOWNLOAD_DIR = folder
        folder_label.config(text=f"Folder: {DOWNLOAD_DIR}")

def download_mp3():
    url = url_entry.get().strip()
    if not url:
        messagebox.showerror("Błąd", "Wklej link do YouTube!")
        return

    status_label.config(text="⏳ Pobieranie...", fg="#00aaff")
    download_button.config(state="disabled")
    folder_button.config(state="disabled")

    def run():
        try:
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
                'noplaylist': True,
                'quiet': True,
                'nocheckcertificate': True,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'http_headers': {
                    'User-Agent': (
                        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                        'AppleWebKit/537.36 (KHTML, like Gecko) '
                        'Chrome/120.0.0.0 Safari/537.36'
                    )
                },
                'jsruntimes': ['deno'],  # <- wymusza użycie Deno
            }

            # Dodaj cookies jeśli istnieje
            if os.path.exists(COOKIES_FILE):
                ydl_opts['cookiefile'] = COOKIES_FILE

            os.makedirs(DOWNLOAD_DIR, exist_ok=True)
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            status_label.config(text=f"✅ Gotowe! Plik w: {DOWNLOAD_DIR}", fg="#00ff88")
            messagebox.showinfo("Sukces", f"MP3 zapisane w:\n{DOWNLOAD_DIR}")

        except Exception as e:
            status_label.config(text="❌ Błąd pobierania", fg="#ff5555")
            messagebox.showerror("Błąd", str(e))

        download_button.config(state="normal")
        folder_button.config(state="normal")

    threading.Thread(target=run, daemon=True).start()


# ===== GUI =====
root = tk.Tk()
root.title("🎧 YouTube MP3 Downloader")
root.geometry("500x320")
root.resizable(False, False)
root.configure(bg="#121212")

# --- Główna ramka ---
frame = tk.Frame(root, bg="#1e1e1e", bd=2, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center", width=480, height=280)

# Tytuł
tk.Label(frame, text="YouTube → MP3 Downloader", font=("Helvetica", 16, "bold"), bg="#1e1e1e", fg="white").pack(pady=10)

# Entry URL
tk.Label(frame, text="Wklej link do YouTube:", bg="#1e1e1e", fg="white").pack(pady=5)
url_entry = tk.Entry(frame, width=45, font=("Helvetica", 11), bg="#2c2c2c", fg="white", insertbackground="white")
url_entry.pack(pady=5)

# Wybór folderu
folder_button = tk.Button(frame, text="📂 Wybierz folder", command=choose_folder, bg="#00aaff", fg="white", activebackground="#0088cc", font=("Helvetica", 11, "bold"))
folder_button.pack(pady=5)
folder_label = tk.Label(frame, text=f"Folder: {DOWNLOAD_DIR}", bg="#1e1e1e", fg="#cccccc", font=("Helvetica", 9), wraplength=400)
folder_label.pack(pady=3)

# Pobierz MP3
download_button = tk.Button(frame, text="⬇️ Pobierz MP3", command=download_mp3, bg="#00ff88", fg="#121212", activebackground="#00cc66", font=("Helvetica", 12, "bold"))
download_button.pack(pady=10)

# Status
status_label = tk.Label(frame, text="", bg="#1e1e1e", fg="white", font=("Helvetica", 10))
status_label.pack(pady=5)

# Stopka
tk.Label(frame, text="Made by Koks 😎", font=("Helvetica", 8), bg="#1e1e1e", fg="#888888").pack(side="bottom", pady=5)

root.mainloop()