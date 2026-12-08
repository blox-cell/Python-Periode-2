# Menu met gerechten en prijzen (dictionary)
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# Functie om het menu netjes te tonen
def toon_menu():
    print("\n--- MENU ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<10} €{prijs:.2f}")
    print("------------\n")

# Functie om een bestelling te plaatsen
def doe_bestelling():
    keuze = input("Wat wilt u bestellen? ").lower()
    if keuze in menu:
        prijs = menu[keuze]
        print(f"U heeft {keuze} besteld. De prijs is €{prijs:.2f}.\n")
    else:
        print("Dat gerecht staat helaas niet op ons menu.\n")

# Welkomstboodschap met jouw naam
print("Welkom bij Restaurant Ismail!")

# Hoofdprogramma met een while-loop
while True:
    print("Hoofdmenu:")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    
    optie = input("Maak uw keuze (1, 2 of 3): ")
    
    if optie == "1":
        toon_menu()
    elif optie == "2":
        doe_bestelling()
    elif optie == "3":
        print("Bedankt voor uw bestelling en tot ziens!")
        break
    else:
        print("Ongeldige invoer. Kies alstublieft 1, 2 of 3.\n")
