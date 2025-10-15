# Dieses Programm ist ein einfacher Taschenrechner, der den Benutzer nach einer mathematischen Operation fragt und das Ergebnis ausgibt.

# Initialisiere eine Variable, um die Schleife zu steuern

fortfahren = 'Nein'

while fortfahren.lower() != 'ja': 
    # Schritt a: Der Benutzer wird aufgefordert, eine Operation auszuwählen
    operation = input("Wählen Sie eine mathematische Operation aus: (A für Addition, S für Subtraktion, M für Multiplikation, D für Division)").upper()

    # Überprüfung, ob der Benutzer einen gültigen Operator eingegeben hat
    if operation not in ['A', 'S', 'M', 'D']:
        print("Ungültige Eingabe! Bitte einen der folgenden Buchstaben eingeben: A, S, M oder D.")
        fortfahren = input("Möchtest du das Programm beenden? (Ja/Nein): ")
        continue

    # Schritt b: Der Benutzer wird nach zwei Zahlen gefragt
    try:
        zahl1 = float(input("Geben Sie die erste Zahl ein: "))
        zahl2 = float(input("Geben Sie die zweite Zahl ein: "))
    except ValueError:
        print("Ungültige Zahl! Bitte geben Sie eine gültige Zahl ein.")
        fortfahren = input("Möchtest du das Programm beenden? (Ja/Nein): ")
        continue

    # Schritt c und d: Durchführung der ausgewählten Operation
    if operation == 'A':
        # Addition
        ergebnis = zahl1 + zahl2
        print(f"Das Ergebnis der Addition ist: {ergebnis}")
    
    elif operation == 'S':
        # Subtraktion
        ergebnis = zahl1 - zahl2
        print(f"Das Ergebnis der Subtraktion ist: {ergebnis}")
    
    elif operation == 'M':
        # Multiplikation
        ergebnis = zahl1 * zahl2
        print(f"Das Ergebnis der Multiplikation ist: {ergebnis}")
    
    elif operation == 'D':
        # Division mit Fehlerbehandlung für Division durch Null
        if zahl2 == 0:
            print("Fehler: Division durch Null ist nicht erlaubt!")
        else:
            ergebnis = zahl1 / zahl2
            print(f"Das Ergebnis der Division ist: {ergebnis}")

    # Abfrage, ob das Programm beendet werden soll
    fortfahren = input("Möchtest du das Programm beenden? (Ja/Nein): ")
