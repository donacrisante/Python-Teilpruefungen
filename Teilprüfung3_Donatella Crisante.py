import json

# a) Liste von Namen aus einer Textdatei lesen

def namen_liste_lesen(textdatei):
    try:
        with open(textdatei, 'r') as datei:
            namen = datei.readlines()
            print("Namenliste:")
            for namen in namenliste:
                print(namen.strip())
        return [name.strip() for name in namen]
    except Exception as e:
        print(f"Ein Fehler ist aufgetreten beim Lesen der Datei: {e}")
        return []
        

# b) Namen in JSON-Format umwandeln und in einer neuen Datei speichern

def namen_speichern(namen, textdatei):
    try:
        with open(textdatei, 'w', encoding='utf-8') as datei:
            json.dump(namen, datei, ensure_ascii=False, indent=4)
            print(f"Namen wurden erfolgreich in {textdatei} gespeichert.")
    except Exception as e:
        print(f"Ein Fehler ist aufgetreten beim Speichern der Datei: {e}")


# c) Benutzeroberfläche in der Konsole implementieren

def benutzeroberflaeche():
    namen = []
    while True:
        aktion = input("Möchten Sie Namen aus einer Datei lesen (l) oder einen Namen in JSON-Datei speichern (s)? (l/s/beenden): ")
        if aktion.lower() == 'beenden':
            print("Programm wird beendet.")
            break
        elif aktion.lower() == 'l':
            textdatei = input("Gib den Namen der Textdatei ein (z.B. namen.txt): ")
            namen = namen_liste_lesen(textdatei)
            if namen:
                print("Gelesene Namen:", namen)
        elif aktion.lower() == 's':
            json_textdatei = input("Gib den Namen der JSON-Datei ein (z.B. namen.json): ")
            namen_speichern(namen, json_textdatei)
        else:
            print("Ungültige Eingabe. Bitte versuche es erneut.")

if __name__ == "__main__":
    benutzeroberflaeche()

            
            
    
    

