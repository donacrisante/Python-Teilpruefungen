buecherei_datenbank = [
    {"Titel": "Python lernen", "Autor": "Max Mustermann", "Jahr": 2020},
    {"Titel": "Fortgeschrittene Python-Programmierung", "Autor": "Erika Musterfrau", "Jahr": 2021},
    {"Titel": "Python lernen", "Autor": "John Doe", "Jahr": 2019}
]

# a) Buchsuche
def suche_buch(titel, autor=None):
    ergebnisse = []
    for buch in buecherei_datenbank:
        if buch["Titel"].lower() == titel.lower() and (autor is None or buch["Autor"].lower() == autor.lower()):
            ergebnisse.append(buch)
    return ergebnisse

# b) Buch hinzufügen
def fuege_buch_hinzu(titel, autor, jahr):
    neues_buch = {"Titel": titel, "Autor": autor, "Jahr": jahr}
    buecherei_datenbank.append(neues_buch)

# c) Bücher nach Jahr filtern
def buecher_nach_jahr(jahr):
    return list(filter(lambda buch: buch["Jahr"] == jahr, buecherei_datenbank))

# d) Anzeige der Bücherei-Datenbank
def zeige_datenbank():
    for buch in buecherei_datenbank:
        print(f"Titel: {buch['Titel']}, Autor: {buch['Autor']}, Jahr: {buch['Jahr']}")

# e) Interaktives Menü
def interaktives_menu():
    while True:
        print("\n--- Bücherei-Verwaltung ---")
        print("1. Buch suchen")
        print("2. Buch hinzufügen")
        print("3. Bücher nach Jahr filtern")
        print("4. Bücherei-Datenbank anzeigen")
        print("5. Programm beenden")
        
        wahl = input("Wählen Sie eine Option (1-5): ")
        
        if wahl == "1":
            titel = input("Geben Sie den Titel des Buches ein: ")
            autor = input("Geben Sie den Autor des Buches ein (optional, Enter für keine Eingabe): ")
            autor = autor if autor else None
            ergebnisse = suche_buch(titel, autor)
            if ergebnisse:
                print("Gefundene Bücher:")
                for buch in ergebnisse:
                    print(f"Titel: {buch['Titel']}, Autor: {buch['Autor']}, Jahr: {buch['Jahr']}")
            else:
                print("Keine Bücher gefunden.")
        
        elif wahl == "2":
            titel = input("Geben Sie den Titel des Buches ein: ")
            autor = input("Geben Sie den Autor des Buches ein: ")
            jahr = int(input("Geben Sie das Erscheinungsjahr des Buches ein: "))
            fuege_buch_hinzu(titel, autor, jahr)
            print(f"Buch '{titel}' wurde hinzugefügt.")
        
        elif wahl == "3":
            jahr = int(input("Geben Sie das Jahr ein, nach dem Sie filtern möchten: "))
            gefilterte_buecher = buecher_nach_jahr(jahr)
            if gefilterte_buecher:
                print(f"Bücher aus dem Jahr {jahr}:")
                for buch in gefilterte_buecher:
                    print(f"Titel: {buch['Titel']}, Autor: {buch['Autor']}, Jahr: {buch['Jahr']}")
            else:
                print(f"Keine Bücher aus dem Jahr {jahr} gefunden.")
        
        elif wahl == "4":
            zeige_datenbank()
        
        elif wahl == "5":
            print("Programm wird beendet. Auf Wiedersehen!")
            break
        
        else:
            print("Ungültige Wahl. Bitte wählen Sie eine Zahl zwischen 1 und 5.")

# Aufrufen des interaktiven Menüs
interaktives_menu()
