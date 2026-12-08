import random


def joaca_runda():
    numar_secret = random.randint(1, 20)
    incercari_ramase = 5
    incercari_folosite = 0

    print("\n--- GHICESTE NUMARUL (1 - 20) ---")
    print("Am ales un numar intre 1 si 20. Ai 5 incercari!")

    while incercari_ramase > 0:
        try:
            ghicire = int(input(f"\n[Incercari ramase: {incercari_ramase}] Introdu un numar: "))

            if ghicire < 1 or ghicire > 20:
                print("Atentie: Numarul trebuie sa fie intre 1 si 20! (Nu ai pierdut incercarea)")
                continue

            incercari_ramase -= 1
            incercari_folosite += 1

            if ghicire == numar_secret:
                print(f"Corect! Ai ghicit numarul {numar_secret} din {incercari_folosite} incercari!")
                return
            elif ghicire < numar_secret:
                print("Prea mic!")
            else:
                print("Prea mare!")

        except ValueError:
            print("Eroare: Introdu un numar intreg valid! (Nu ai pierdut incercarea)")

    print(f"\nAi ramas fara incercari! Numarul secret era: {numar_secret}.")


while True:
    joaca_runda()
    din_nou = input("\nVrei sa joci din nou? (da/nu): ")
    if din_nou.lower() != "da":
        print("Multumesc pentru joc!")
        break