class Buch:
    def __init__(self, titel, autor, kategorie, preis):
        self.titel = titel
        self.autor = autor
        self.kategorie = kategorie
        self.preis = preis

    def __str__(self):
        return f"'{self.titel}' von {self.autor} ({self.kategorie}) - {self.preis:.2f} €"

class Buchladen:
    def __init__(self):
        self.inventar = []

    def buch_hinzufuegen(self, buch):
        self.inventar.append(buch)

    def suche_nach_kategorie(self, kategorie):
        return [buch for buch in self.inventar if buch.kategorie.lower() == kategorie.lower()]

    def berechne_gesamtpreis(self, buchliste):
        return sum(buch.preis for buch in buchliste)
    

# Buchladen erstellen
laden = Buchladen()

# Beispiel-Bücher erstellen
buch1 = Buch("Der kleine Prinz", "Antoine de Saint-Exupéry", "Roman", 9.99)
buch2 = Buch("Eine kurze Geschichte der Menschheit", "Yuval Noah Harari", "Sachbuch", 14.99)
buch3 = Buch("Physik für Dummies", "Steven Holzner", "Wissenschaft", 19.95)
buch4 = Buch("1984", "George Orwell", "Roman", 8.49)

# Bücher dem Inventar hinzufügen
laden.buch_hinzufuegen(buch1)
laden.buch_hinzufuegen(buch2)
laden.buch_hinzufuegen(buch3)
laden.buch_hinzufuegen(buch4)

# Nach Kategorie suchen
print("📚 Romane im Sortiment:")
romane = laden.suche_nach_kategorie("Roman")
for buch in romane:
    print(" -", buch)

# Gesamtpreis berechnen
auswahl = [buch1, buch4]
gesamtpreis = laden.berechne_gesamtpreis(auswahl)
print(f"\n🧾 Gesamtpreis für Auswahl: {gesamtpreis:.2f} €")
