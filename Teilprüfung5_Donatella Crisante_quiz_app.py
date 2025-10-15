from tkinter import *
from tkinter import messagebox, filedialog
from threading import Thread
import time
import json

# Beispiel-Fragen
fragen_liste = [
    {"frage": "Wie heißt die Hauptstadt von Frankreich?", "antworten": ["Berlin", "Paris", "Rom", "Madrid"], "richtig": "Paris"},
    {"frage": "Welche Zahl ist eine Primzahl?", "antworten": ["4", "6", "7", "9"], "richtig": "7"},
    {"frage": "Welcher Planet ist der Sonne am nächsten?", "antworten": ["Venus", "Merkur", "Mars", "Jupiter"], "richtig": "Merkur"}
]

# GUI aufbauen
fenster = Tk()
fenster.title("Einfaches Quiz")
fenster.geometry("500x400")

antwort_var = StringVar()
antworten = []
aktuelle_frage_index = 0
antworten_ergebnisse = []
timer_thread = None
timer_laeuft = False


# GUI-Elemente
frage_label = Label(fenster, text="", font=("Arial", 12), wraplength=450, justify="left")
frage_label.pack(pady=10)

radiobuttons = []

for i in range(4):
    rb = Radiobutton(fenster, text="", variable=antwort_var, value="", anchor="w", justify="left")
    rb.pack(anchor="w", padx=20, pady=2)
    radiobuttons.append(rb)

timer_label = Label(fenster, text="Zeit: 30", font=("Arial", 12), fg="red")
timer_label.pack(pady=10)

button_frame = Frame(fenster)
button_frame.pack(pady=5)

naechste_button = Button(button_frame, text="Nächste Frage", command=lambda: naechste_frage(True))
naechste_button.grid(row=0, column=0, padx=10)

speichern_button = Button(button_frame, text="Ergebnisse speichern", command=lambda: ergebnisse_speichern())
speichern_button.grid(row=0, column=1, padx=10)


# Timer-Funktion mit Thread
def starte_timer():
    global timer_laeuft, timer_thread

    timer_laeuft = True

    def run_timer():
        sekunden = 30
        while sekunden >= 0 and timer_laeuft:
            timer_label.config(text=f"Zeit: {sekunden}")
            time.sleep(1)
            sekunden -= 1

        if timer_laeuft:
            timer_label.config(text="Zeit abgelaufen!")
            naechste_frage(False)

    timer_thread = Thread(target=run_timer, daemon=True)
    timer_thread.start()

# Funktion zur Anzeige der Frage
def frage_anzeigen(index):
    global antwort_var

    frage = fragen_liste[index]
    frage_label.config(text=frage["frage"])
    antwort_var.set(None)  # Auswahl zurücksetzen

    for i in range(4):
        radiobuttons[i].config(text=frage["antworten"][i], value=frage["antworten"][i])

    starte_timer()

# Funktion für "Nächste Frage"
def naechste_frage(speichern):
    global aktuelle_frage_index, timer_laeuft

    timer_laeuft = False  # Stoppt aktuellen Timer

    if speichern:
        user_antwort = antwort_var.get()
        frage = fragen_liste[aktuelle_frage_index]
        antworten_ergebnisse.append({
            "frage": frage["frage"],
            "gewaehlt": user_antwort if user_antwort else "Keine Antwort",
            "korrekt": frage["richtig"]
        })

    aktuelle_frage_index += 1

    if aktuelle_frage_index < len(fragen_liste):
        frage_anzeigen(aktuelle_frage_index)
    else:
        frage_label.config(text="Quiz beendet!")
        for rb in radiobuttons:
            rb.config(text="", value="")
        timer_label.config(text="")
        naechste_button.config(state="disabled")
        messagebox.showinfo("Fertig", "Du hast alle Fragen beantwortet.")

# Funktion zum Speichern der Ergebnisse
def ergebnisse_speichern():
    dateipfad = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON-Dateien", "*.json")],
        title="Ergebnisse speichern"
    )
    if dateipfad:
        try:
            with open(dateipfad, "w", encoding="utf-8") as file:
                json.dump(antworten_ergebnisse, file, indent=4, ensure_ascii=False)
            messagebox.showinfo("Gespeichert", "Ergebnisse wurden gespeichert.")
        except Exception as e:
            messagebox.showerror("Fehler", f"Fehler beim Speichern: {e}")

# Start mit erster Frage
frage_anzeigen(aktuelle_frage_index)

# GUI starten
fenster.mainloop()
