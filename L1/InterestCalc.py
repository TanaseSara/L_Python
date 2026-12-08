def calculeaza_dobanda_simpla(principal, rate, time):
    return (principal * rate * time) / 100


def calculeaza_dobanda_compusa(principal, rate, time):
    suma_totala = principal * ((1 + rate / 100) ** time)
    return suma_totala - principal


while True:
    print("\n--- CALCULATOR DOBANDA ---")
    try:
        principal = float(input("Suma initiala (Principal): "))
        rate = float(input("Rata anuala a dobanzii (%): "))
        time = float(input("Timpul (in ani): "))

        if principal <= 0 or rate < 0 or time <= 0:
            print("Eroare: Suma si timpul trebuie sa fie mai mari decat 0, iar rata nu poate fi negativa!")
            continue

        dobanda_simpla = calculeaza_dobanda_simpla(principal, rate, time)
        total_simplu = principal + dobanda_simpla

        dobanda_compusa = calculeaza_dobanda_compusa(principal, rate, time)
        total_compus = principal + dobanda_compusa

        print("\n--- REZULTATE ---")
        print(f"Dobanda simpla:  {dobanda_simpla:.2f} | Suma totala: {total_simplu:.2f}")
        print(f"Dobanda compusa: {dobanda_compusa:.2f} | Suma totala: {total_compus:.2f}")

    except ValueError:
        print("Eroare: Introdu doar valori numerice valide!")
        continue

    continua = input("\nVrei sa faci alt calcul? (da/nu): ")
    if continua.lower() != "da":
        print("La revedere!")
        break