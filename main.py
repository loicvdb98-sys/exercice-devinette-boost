import random

print("=== Jeu de devinette amélioré ===")

continuer = "oui"

while continuer == "oui":
    nombre_secret = random.randint(1, 100)
    tentatives = 0
    trouve = False

    print("\nUn nombre entre 1 et 100 a été généré.")

    while not trouve:
        guess = int(input("Votre devinette : "))
        tentatives += 1

        if guess < nombre_secret:
            print("Trop petit !")
        elif guess > nombre_secret:
            print("Trop grand !")
        else:
            print("Bravo ! Vous avez trouvé !")
            trouve = True

        if not trouve:
            continuer = input("Voulez-vous continuer cette partie ? (oui/non) : ").lower()
            if continuer != "oui":
                break

    print(f"Nombre total de tentatives : {tentatives}")

    if continuer == "oui":
        continuer = input("\nVoulez-vous jouer une nouvelle partie ? (oui/non) : ").lower()

print("\nMerci d'avoir joué !")
