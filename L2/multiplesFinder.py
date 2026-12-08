def gaseste_multipli(x, y):
    # Generam lista multiplilor lui x strict mai mici decat y (incepand de la x)
    return list(range(x, y, x))


while True:
    print("\n--- CAUTATOR DE MULTIPLI ---")
    try:
        x = int(input("Introdu numarul x (baza): "))
        y = int(input("Introdu limita superioara y: "))

        if x <= 0 or y <= 0:
            print("Eroare: Te rog sa introduci numere intregi strict pozitive (> 0)!")
            continue

        multipli = gaseste_multipli(x, y)

        if not multipli:
            print(f"Nu exista niciun multiplu pozitiv al lui {x} strict mai mic decat {y}.")
        else:
            print(f"Multiplii lui {x} mai mici decat {y}: {', '.join(map(str, multipli))}")
            print(f"Total gasiti: {len(multipli)} | Suma lor: {sum(multipli)}")

    except ValueError:
        print("Eroare: Trebuie sa introduci doar numere intregi!")
        continue

    continua = input("\nVrei sa cauti alti multipli? (da/nu): ")
    if continua.lower() != "da":
        print("La revedere!")
        break