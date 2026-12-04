RESTAURANT_NAAM = "Restaurant Hasan"

menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50,
}


def toon_menu(menu):
    """Toon alle gerechten en hun prijzen."""
    print("\n--- MENU ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<10} EUR {prijs:.2f}")
    print("------------")


def doe_bestelling(menu):
    """Vraag om een gerecht en controleer of het op het menu staat."""
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht in menu:
        prijs = menu[gerecht]
        print(f"Uw {gerecht} wordt besteld. De prijs is EUR {prijs:.2f}.")
    else:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")


def main():
    """Toon het hoofdmenu en verwerk de keuzes van de klant."""
    print(f"Welkom bij {RESTAURANT_NAAM}!")

    while True:
        print("\n--- HOOFDMENU ---")
        print("1 - Toon het menu")
        print("2 - Doe een bestelling")
        print("3 - Rond de bestelling af")

        keuze = input("Maak een keuze (1, 2 of 3): ").strip()

        if keuze == "1":
            toon_menu(menu)
        elif keuze == "2":
            doe_bestelling(menu)
        elif keuze == "3":
            print("Bedankt voor uw bestelling. Tot ziens!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2 of 3.")


if __name__ == "__main__":
    main()
