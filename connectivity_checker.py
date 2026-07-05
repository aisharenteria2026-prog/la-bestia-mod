import tkinter as tk
from tkinter import ttk, messagebox
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
import re


def check_website():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Entrada vacía", "Por favor, ingresa una dirección web.")
        return

    if not re.match(r'^https?://', url):
        url = 'https://' + url

    status_label.config(text="Verificando...", foreground="#d4af37")
    root.update()

    try:
        response = urlopen(url, timeout=10)
        code = response.getcode()
        if code == 200:
            status_label.config(
                text=f"✓ SITIO EN LÍNEA — Código HTTP: {code}",
                foreground="#00cc66"
            )
            result_indicator.config(
                text="● FUNCIONANDO",
                foreground="#00cc66"
            )
        else:
            status_label.config(
                text=f"⚠ Código HTTP: {code}",
                foreground="#ffaa00"
            )
            result_indicator.config(
                text="● RESPUESTA INESPERADA",
                foreground="#ffaa00"
            )
        response.close()
    except HTTPError as e:
        status_label.config(
            text=f"✗ Error HTTP: {e.code} {e.reason}",
            foreground="#ff4444"
        )
        result_indicator.config(
            text="● NO DISPONIBLE",
            foreground="#ff4444"
        )
    except URLError as e:
        status_label.config(
            text=f"✗ No se pudo conectar: {e.reason}",
            foreground="#ff4444"
        )
        result_indicator.config(
            text="● NO DISPONIBLE",
            foreground="#ff4444"
        )
    except Exception as e:
        status_label.config(
            text=f"✗ Error: {str(e)}",
            foreground="#ff4444"
        )
        result_indicator.config(
            text="● ERROR",
            foreground="#ff4444"
        )


def clear_entry():
    url_entry.delete(0, tk.END)
    status_label.config(text="Esperando URL...", foreground="#888888")
    result_indicator.config(text="○ SIN VERIFICAR", foreground="#888888")


def on_enter(event):
    check_website()


root = tk.Tk()
root.title("Comprobador de Conectividad — La Bestia Mod")
root.geometry("520x340")
root.configure(bg="#0a0a0a")
root.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")

main_frame = tk.Frame(root, bg="#0a0a0a", padx=30, pady=30)
main_frame.pack(fill=tk.BOTH, expand=True)

title_label = tk.Label(
    main_frame,
    text="LA BESTIA MOD",
    font=("Helvetica", 16, "bold"),
    fg="#d4af37",
    bg="#0a0a0a"
)
title_label.pack(pady=(0, 5))

subtitle_label = tk.Label(
    main_frame,
    text="Comprobador de Conectividad de Sitios Web",
    font=("Helvetica", 10),
    fg="#6b8cbe",
    bg="#0a0a0a"
)
subtitle_label.pack(pady=(0, 20))

url_frame = tk.Frame(main_frame, bg="#0a0a0a")
url_frame.pack(fill=tk.X, pady=(0, 15))

url_label = tk.Label(
    url_frame,
    text="URL:",
    font=("Helvetica", 10, "bold"),
    fg="#ffffff",
    bg="#0a0a0a"
)
url_label.pack(anchor=tk.W, pady=(0, 5))

url_entry = tk.Entry(
    url_frame,
    font=("Helvetica", 12),
    bg="#1a1a2e",
    fg="#ffffff",
    insertbackground="#d4af37",
    relief=tk.FLAT,
    bd=2,
    highlightthickness=1,
    highlightcolor="#d4af37",
    highlightbackground="#333333"
)
url_entry.pack(fill=tk.X, ipady=8)
url_entry.insert(0, "ejemplo.com")
url_entry.bind("<Return>", on_enter)
url_entry.bind("<FocusIn>", lambda e: url_entry.selection_range(0, tk.END))

button_frame = tk.Frame(main_frame, bg="#0a0a0a")
button_frame.pack(fill=tk.X, pady=(5, 15))

check_btn = tk.Button(
    button_frame,
    text="VERIFICAR",
    font=("Helvetica", 10, "bold"),
    bg="#d4af37",
    fg="#000000",
    activebackground="#b8860b",
    activeforeground="#000000",
    relief=tk.FLAT,
    padx=20,
    pady=8,
    cursor="hand2",
    command=check_website
)
check_btn.pack(side=tk.LEFT, padx=(0, 10))

clear_btn = tk.Button(
    button_frame,
    text="LIMPIAR",
    font=("Helvetica", 10),
    bg="#1a1a2e",
    fg="#6b8cbe",
    activebackground="#0d1b2a",
    activeforeground="#ffffff",
    relief=tk.FLAT,
    padx=20,
    pady=8,
    cursor="hand2",
    command=clear_entry
)
clear_btn.pack(side=tk.LEFT)

result_frame = tk.Frame(main_frame, bg="#0d1b2a", bd=1, relief=tk.FLAT)
result_frame.pack(fill=tk.X, ipady=10)

result_indicator = tk.Label(
    result_frame,
    text="○ SIN VERIFICAR",
    font=("Helvetica", 11, "bold"),
    fg="#888888",
    bg="#0d1b2a",
    pady=5
)
result_indicator.pack()

status_label = tk.Label(
    result_frame,
    text="Esperando URL...",
    font=("Helvetica", 9),
    fg="#888888",
    bg="#0d1b2a"
)
status_label.pack()

footer_label = tk.Label(
    main_frame,
    text="© 2026 La Bestia Mod — Herramienta de conectividad",
    font=("Helvetica", 7),
    fg="#444444",
    bg="#0a0a0a"
)
footer_label.pack(side=tk.BOTTOM, pady=(10, 0))

root.mainloop()
