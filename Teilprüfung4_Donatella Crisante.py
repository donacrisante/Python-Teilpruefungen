import re
import json

def analyse_feedback_datei(dateiname):
    try:
        # a) Datei öffnen und den Inhalt lesen
        with open(dateiname, 'r', encoding='utf-8') as file:
            feedback_text = file.read()

        # b) Reguläre Ausdrücke, um alle Datumsangaben im Format DD.MM.YYYY zu extrahieren
        daten_pattern = r'\b(\d{2}\.\d{2}\.\d{4})\b'
        daten = re.findall(daten_pattern, feedback_text)

        # c) Zählen, wie oft jedes Datum vorkommt, und in einem Dictionary speichern
        datum_vorkommen = {}
        for datum in daten:
            if datum in datum_vorkommen:
                datum_vorkommen[datum] += 1
            else:
                datum_vorkommen[datum] = 1

        # d) Identifizieren von Kommentaren mit dem Wort "exzellent"
        exzellente_kommentare = []
        feedback_zeilen = feedback_text.split('\n')
        for zeile in feedback_zeilen:
            if 'exzellent' in zeile.lower():
                exzellente_kommentare.append(zeile.strip())

        # e) Speichern der Ergebnisse in JSON-Dateien
        with open('datums_vorkommen.json', 'w', encoding='utf-8') as json_file:
            json.dump(datum_vorkommen, json_file, ensure_ascii=False, indent=4)

        with open('exzellente_feedbacks.json', 'w', encoding='utf-8') as json_file:
            json.dump(exzellente_kommentare, json_file, ensure_ascii=False, indent=4)

        # Ausgabe von Erfolgsmeldungen mit Unicode-Zeichen
        print("Operation erfolgreich abgeschlossen! \u2705")
        print(f"Gefundene Datumsangaben: {len(daten)}")
        print(f"Anzahl der 'exzellenten' Kommentare: {len(exzellente_kommentare)}")

    except FileNotFoundError:
        print("Fehler: Die Datei wurde nicht gefunden. \U0001F6D1")
    except IOError as e:
        print(f"Ein Fehler beim Lesen der Datei ist aufgetreten: {e} \U0001F6D1")
    except Exception as e:
        print(f"Unbekannter Fehler: {e} \U0001F6D1")

# Testen der Funktion mit einer Beispiel-Feedback-Datei
if __name__ == '__main__':
    dateiname = 'feedback.txt'

# h) Testdatei erstellen
test_feedback = '''01.01.2023: Der Service war exzellent! Ich bin sehr zufrieden.
02.02.2023: Alles war in Ordnung, aber der Service könnte besser sein.
03.03.2023: Exzellentes Essen, aber die Atmosphäre könnte verbessert werden.
01.01.2023: Toller Service und exzellentes Personal.
05.05.2023: Einmalige Erfahrung! Exzellent!'''
    
    with open(dateiname, 'w', encoding='utf-8') as file:
        file.write(test_feedback)
    
# Aufruf der Analysefunktion
analyse_feedback_datei(dateiname)
