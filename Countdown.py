import time

#1. Erst die Eingabe holen (außerhalb while Schleife)
while True:
    try:
        sekunden = int(input("Wie viele Sekunden geht der Countdown? "))
        if sekunden > 0:
            break
        else:
            print("Bitte gib eine Zahl größer 0 ein")
    except ValueError:
        print("Bitte eine Zahl eingeben")
        sekunden = 0 # Damit die Schleife unten gar nicht erst startet


#2. dann die Schleife starten
while sekunden > 0:
    print(sekunden) # Zeit anzeigen
    time.sleep(1)   # warten
    sekunden -= 1   # nur 1 Sekunde abziehen

print("Zeit abgelaufen")


