import math


def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


while True:
    print("\n--- DISTANTA EUCLIDEANA INTRE DOUA PUNCTE ---")
    try:
        x1 = float(input("Introdu x1: "))
        y1 = float(input("Introdu y1: "))
        x2 = float(input("Introdu x2: "))
        y2 = float(input("Introdu y2: "))

        d = distance(x1, y1, x2, y2)
        print(f"Distanta dintre ({x1}, {y1}) si ({x2}, {y2}) este: {d:.4f}")
        if d == 0:
            print("(Cele doua puncte coincid.)")

    except ValueError:
        print("Eroare: Coordonatele trebuie sa fie valori numerice!")
        continue

    if input("\nCalculezi alta distanta? (da/nu): ").lower() != "da":
        print("La revedere!")
        break