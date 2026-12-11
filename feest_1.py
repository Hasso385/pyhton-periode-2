

aanmeldingen = set()  
playlist = []         
status = {}            


def menu():
    print("\n1 aanmelden   2 aanmeldingen   3 nummer toevoegen   4 playlist")
    print("5 betalen     6 aanwezig       7 status             8 stoppen")


def aanmelden():
    for naam in input("Namen (komma gescheiden): ").split(","):
        naam = naam.strip()
        if naam == "":
            continue
        if naam in aanmeldingen:
            print(naam, "was al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld.")


def bekijk_aanmeldingen():
    for naam in aanmeldingen:
        print(naam)
    if not aanmeldingen:
        print("Nog geen aanmeldingen.")


def nummer_toevoegen():
    titel = input("Titel: ")
    artiest = input("Artiest: ")
    playlist.append((artiest, titel))
    print("Nummer toegevoegd.")


def bekijk_playlist():
    for artiest, titel in playlist:
        print(artiest, "-", titel)
    if not playlist:
        print("Playlist is leeg.")


def betalen():
    naam = input("Wie heeft er betaald? ")
    if naam in status:
        status[naam] = (True, status[naam][1])
        print("Betaling van", naam, "verwerkt.")
    else:
        print(naam, "is niet aangemeld.")


def aanwezigheid():
    naam = input("Wie is er aanwezig? ")
    if naam in status:
        status[naam] = (status[naam][0], True)
        print(naam, "is aanwezig.")
    else:
        print(naam, "is niet aangemeld.")


def bekijk_status():
    naam = input("Van wie wil je de status? ")
    if naam in status:
        print(naam, "is aangemeld. Betaald:", status[naam][0], "Aanwezig:", status[naam][1])
    else:
        print(naam, "is niet aangemeld.")


def main():
    while True:
        menu()
        keuze = input("Kies je optie: ")
        match keuze:
            case "1":
                aanmelden()
            case "2":
                bekijk_aanmeldingen()
            case "3":
                nummer_toevoegen()
            case "4":
                bekijk_playlist()
            case "5":
                betalen()
            case "6":
                aanwezigheid()
            case "7":
                bekijk_status()
            case "8":
                print("Einde programma.")
                break
            case _:
                print("Ongeldige input.")


main()
