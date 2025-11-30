import tkinter as tk
from tkinter import *

# =========================
#   KALKULATOR IBNU
#   DARK MODE + COLORS
# =========================

window = Tk()
window.title("Kalkulator Ibnu - Dark Mode Colorful")
window.geometry("330x500")
window.resizable(False, False)
window.configure(bg="#000000")

# Warna-warna
bg_color = "#1e1e1e"
angka_color = "#2b3a67"        # Biru gelap
operator_color = "#6a1b9a"     # Ungu
equal_color = "#2e7d32"        # Hijau tua
equal_active = "#43a047"       # Hijau terang
clear_color = "#c62828"        # Merah
clear_active = "#d32f2f"       # Merah terang
text_color = "white"

# Layar tampilan
hasil = StringVar()
layar = Entry(
    window,
    textvariable=hasil,
    font=("Consolas", 26),
    bd=0,
    justify="right",
    bg=bg_color,
    fg=text_color
)
layar.pack(fill="x", padx=10, pady=25)

angka = ""

# Fungsi
def tekan(tombol):
    global angka
    angka += str(tombol)
    hasil.set(angka)

def hapus():
    global angka
    angka = ""
    hasil.set("")

def hitung():
    global angka
    try:
        total = str(eval(angka))
        hasil.set(total)
        angka = total
    except:
        hasil.set("Error")
        angka = ""

# Frame tombol
frame = Frame(window, bg=bg_color)
frame.pack()

# Tombol data: (text, row, col)
tombol_list = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

# Membuat tombol
for (text, r, c) in tombol_list:
    if text in "0123456789.":
        color = angka_color
        active = "#092a8d"
    elif text == "=":
        color = equal_color
        active = equal_active
    else:
        color = operator_color
        active = "#8e24aa"

    btn = tk.Button(
        frame, text=text, width=5, height=2,
        font=("Consolas", 16, "bold"),
        bg=color, fg=text_color,
        activebackground=active, activeforeground=text_color,
        relief="flat",
        command=(hitung if text == "=" else lambda t=text: tekan(t))
    )
    btn.grid(row=r, column=c, padx=5, pady=5)

# Tombol CLEAR
tk.Button(
    window, text="CLEAR", font=("Consolas", 16, "bold"),
    bg=clear_color, fg="white", relief="flat",
    activebackground=clear_active,
    padx=130, pady=15,
    command=hapus
).pack(pady=15)

window.mainloop()
