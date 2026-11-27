
print("Welcome to the Fantasy Item Shop!")

player_name = input("What is your name? ")
player_gold = 100
inventory = []

print("\nHello " + player_name + "! You have " + str(player_gold) + " gold.")

items = ["Sword", "Shield", "Potion", "Bow"]
prices = [50, 40, 20, 60]

while True:
    print("\n Fantasy Item Shop \n")

    for i in range(len(items)):
        print(str(i + 1) + ". Buy " + items[i] + " (" + str(prices[i]) + " gold)")

    print("5. View Inventory")
    print("6. Exit Shop")

    choice = input("\nWhat would you like to do? ")

    match choice:
        case "1" | "2" | "3" | "4":
            index = int(choice) - 1
            item = items[index]
            price = prices[index]

            if player_gold >= price:
                player_gold = player_gold - price
                inventory.append(item)
                print("\nYou bought a " + item + "!")
                print("Remaining gold:", player_gold)
            else:
                print("\nYou don't have enough gold!")

        case "5":
            if len(inventory) == 0:
                print("\nYour inventory is empty!")
            else:
                print("\nYour inventory:")
                for item in inventory:
                    print("- " + item)

        case "6":
            print("\nThanks for visiting, " + player_name + "!")
            print("You have " + str(player_gold) + " gold left.")
            break

        case _:
            print("\nInvalid option. Choose a number from 1 to 6.")
