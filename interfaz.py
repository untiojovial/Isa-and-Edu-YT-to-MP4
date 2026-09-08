"""
Interfaz gráfica ligera para YT to MP4.

Usa tkinter, que ya viene incluido en la instalación estándar de Python
(en Windows y macOS siempre; en Linux a veces hay que instalar el paquete
del sistema, ver el README). Por eso esta interfaz no suma ninguna
dependencia nueva más allá de la que ya pide requirements.txt (yt-dlp):
no hace falta instalar PyQt, wxPython, ni levantar un servidor web para
tener una ventana con la que descargar el video.

La descarga corre en un hilo aparte para que la ventana no se congele
mientras yt-dlp trabaja, y una barra de progreso se actualiza en vivo
usando los progress_hooks de yt-dlp.
"""

import os
import threading
import tkinter as tk
from tkinter import messagebox, ttk

import yt_dlp

from main import OUTPUT_DIR

APP_TITLE = "YT to MP4"


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_TITLE)
        self.resizable(False, False)
        self._build_widgets()

    def _build_widgets(self) -> None:
        pad = {"padx": 14, "pady": 6}

        tk.Label(self, text="Link de YouTube:").pack(anchor="w", **pad)

        self.url_var = tk.StringVar()
        self.entry = tk.Entry(self, textvariable=self.url_var, width=52)
        self.entry.pack(**pad)
        self.entry.focus()
        self.entry.bind("<Return>", lambda _event: self.on_download())

        self.download_btn = tk.Button(
            self, text="Descargar MP4", command=self.on_download, width=20
        )
        self.download_btn.pack(**pad)

        self.progress = ttk.Progressbar(
            self, orient="horizontal", length=400, mode="determinate"
        )
        self.progress.pack(**pad)

        self.status_var = tk.StringVar(value="Esperá un link y tocá 'Descargar MP4'.")
        tk.Label(self, textvariable=self.status_var, fg="gray").pack(anchor="w", **pad)

    def on_download(self) -> None:
        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning(APP_TITLE, "Pegá un link de YouTube primero.")
            return

        self.download_btn.config(state="disabled")
        self.status_var.set("Descargando...")
        self.progress["value"] = 0

        threading.Thread(target=self._download_thread, args=(url,), daemon=True).start()

    def _download_thread(self, url: str) -> None:
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        ydl_opts = {
            "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "outtmpl": os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
            "noplaylist": True,
            "merge_output_format": "mp4",
            "progress_hooks": [self._progress_hook],
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
        except yt_dlp.utils.DownloadError as error:
            self.after(0, self._on_error, str(error))
            return

        self.after(0, self._on_success)

    def _progress_hook(self, d: dict) -> None:
        if d.get("status") == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            downloaded = d.get("downloaded_bytes", 0)
            if total:
                percent = downloaded / total * 100
                self.after(0, self._set_progress, percent)
        elif d.get("status") == "finished":
            self.after(0, self._set_progress, 100)
            self.after(0, self.status_var.set, "Uniendo video y audio con ffmpeg...")

    def _set_progress(self, percent: float) -> None:
        self.progress["value"] = percent

    def _on_success(self) -> None:
        self.download_btn.config(state="normal")
        self.status_var.set(f"Listo. Revisá la carpeta '{OUTPUT_DIR}'.")
        messagebox.showinfo(APP_TITLE, "Descarga completa.")

    def _on_error(self, message: str) -> None:
        self.download_btn.config(state="normal")
        self.status_var.set("Hubo un error en la descarga.")
        messagebox.showerror(APP_TITLE, f"No se pudo descargar el video:\n{message}")


def main() -> None:
    App().mainloop()


if __name__ == "__main__":
    main()
