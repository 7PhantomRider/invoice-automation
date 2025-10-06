import tkinter as tk
import os
from tkinter import messagebox
from tkinter import PhotoImage
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from datetime import datetime


#sciezki
folder = "/Users/seweryn/Documents/Seweryn/Ultra Visuals/Workspace/Apps/Finance Assistant"
template_pdf = f"{folder}/FakturaPusta.pdf"
filled_pdf = f"{folder}/tymczasowy_overlay.pdf"
final_pdf = f"{folder}/FakturaEXP.pdf"
font_dir = f"{folder}/Lato"

#fonty
pdfmetrics.registerFont(TTFont("Lato-Regular", f"{font_dir}-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Lato-Black", f"{font_dir}-Black.ttf"))
pdfmetrics.registerFont(TTFont("Lato-Light", f"{font_dir}-Light.ttf"))

#faktura
def generuj_fakture(dane):
    c = canvas.Canvas(filled_pdf, pagesize=A4)

    def draw_text(text, x, y, font="Lato-Regular", size=10, align="left"):
        c.setFont(font, size)
        if align == "right":
            c.drawRightString(x, y, text)
        else:
            c.drawString(x, y, text)

    draw_text(dane["data_wystawienia"], 123.24, 800.42 - 7.4, font="Lato-Light", size=10)
    draw_text(dane["data_sprzedazy"], 123.24, 788.40 - 7.4, font="Lato-Light", size=10)
    draw_text(dane["platnosc"], 123.24, 776.55 - 7.4, font="Lato-Light", size=10)
    draw_text(dane["nr_faktury"], 541.3, 693, font="Lato-Light", size=15, align="right")

    draw_text(dane["sprzedawca"], 220, 650)
    draw_text(dane["s-kod-pocztowy"], 220, 638)
    draw_text(dane["s-ulica"], 220, 626)
    draw_text(dane["s-kontakt"], 220, 614)
    draw_text(dane["s-nip"], 370, 650)
    draw_text(dane["s-bank"], 370, 638)
    draw_text(dane["s-nr-konta"], 370, 626)

    draw_text(dane["nabywca"], 220, 570)
    draw_text(dane["n-kod-pocztowy"], 220, 558)
    draw_text(dane["n-ulica"], 220, 546)
    draw_text(dane["n-kontakt"], 220, 534)
    draw_text(dane["n-nip"], 370, 570)
    draw_text(dane["n-bank"], 370, 558)
    draw_text(dane["n-nr-konta"], 370, 546)

    draw_text(dane["usluga_1"], 40.1, 488, font="Lato-Black", size=16.8)
    draw_text(dane["cena_1"], 343+48, 469, size=10, align="right")
    draw_text(dane["cena_1"], 402+62, 469, size=10, align="right")
    draw_text(dane["cena_1"], 476+65, 469, size=10, align="right")

    draw_text(dane["usluga_2"], 40.1, 400, font="Lato-Black", size=16.8)
    draw_text(dane["cena_2"], 391, 380, size=10, align="right")
    draw_text(dane["cena_2"], 461+3, 380, size=10, align="right")
    draw_text(dane["cena_2"], 535+6, 380, size=10, align="right")

    draw_text(dane["kwota_oplacona"], 476+65, 323.5, size=10, align="right")
    draw_text(dane["kwota_oplacona"], 476+65, 308.75, size=10, align="right")
    draw_text(dane["kwota_oplacona"], 552.3, 87.1, font="Lato-Black", size=36, align="right")

    c.save()

    reader = PdfReader(template_pdf)
    writer = PdfWriter()

    with open(filled_pdf, "rb") as overlay_f:
        overlay_page = PdfReader(overlay_f).pages[0]
        reader.pages[0].merge_page(overlay_page)
        writer.add_page(reader.pages[0])

    with open(final_pdf, "wb") as output_f:
        writer.write(output_f)

    os.remove(filled_pdf)
    messagebox.showinfo("Sukces", f"Faktura wygenerowana: {final_pdf}")

#interfejs graficzny
root = tk.Tk()
icon = PhotoImage(file="/Users/seweryn/Documents/Seweryn/Ultra Visuals/Workspace/Apps/Finance Assistant/icon.png")
root.iconphoto(True, icon)
root.title("Finance Assistant")

fields = [
    "data_wystawienia", "data_sprzedazy", "platnosc", "nr_faktury",
    "sprzedawca", "s-kod-pocztowy", "s-ulica", "s-kontakt", "s-nip", "s-bank", "s-nr-konta",
    "nabywca", "n-kod-pocztowy", "n-ulica", "n-kontakt", "n-nip", "n-bank", "n-nr-konta",
    "usluga_1", "cena_1", "usluga_2", "cena_2", "kwota_oplacona"
]

entries = {}

default_dane = {
    "data_wystawienia": datetime.now().strftime("%d / %m / %Y"),
    "data_sprzedazy": datetime.now().strftime("%d / %m / %Y"),
    "platnosc": "Przelew",
    "nr_faktury": "000 / " + datetime.now().strftime("%m") + " / " + datetime.now().strftime("%Y"),
    "sprzedawca": "Tomasz Dziwak Ultra Visuals",
    "s-kod-pocztowy": "55-200 Stanowice",
    "s-ulica": "Malinowa 16",
    "s-kontakt": "kontakt@ultravisuals.pl",
    "s-nip": "NIP 9121947683",
    "s-bank": "Santander Bank",
    "s-nr-konta": "52109024280000000160446426",
    "nabywca": "",
    "n-kod-pocztowy": "",
    "n-ulica": "",
    "n-kontakt": "",
    "n-nip": "",
    "n-bank": "",
    "n-nr-konta": "",
    "usluga_1": "FOTOGRAFIA",
    "cena_1": " PLN",
    "usluga_2": "",
    "cena_2": " PLN",
    "kwota_oplacona": " PLN",
}

for i, field in enumerate(fields):
    label = tk.Label(root, text=field)
    label.grid(row=i, column=0, sticky="w")
    entry = tk.Entry(root, width=40)
    if field in default_dane:
        entry.insert(0, default_dane[field])
    entry.grid(row=i, column=1)
    entries[field] = entry
    
def on_submit():
    dane = {field: entries[field].get() for field in fields}
    generuj_fakture(dane)


btn = tk.Button(root, text="Generuj ✅", command=on_submit)
btn.grid(row=len(fields), column=0, columnspan=2, pady=10)

root.mainloop()

