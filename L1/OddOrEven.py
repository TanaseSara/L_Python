def analizeaza_numar(n):
    paritate = "PAR" if n % 2 == 0 else "IMPAR"

    if n > 0:
        semn = "pozitiv"
    elif n < 0:
        semn = "negativ"
    else:
        semn = "neutru (zero)"

    print(f"-> Numarul {n} este {paritate} si {semn}.")

    if n != 0 and n % 10 == 0:
        print("-> Bonus: Este si multiplu de 10!")
    elif n != 0 and n % 5 == 0:
        print("-> Bonus: Este si multiplu de 5!")


while True:
    intrare = input("\nIntrodu un numar intreg (sau scrie 'exit' pentru a iesi): ")

    if intrare.lower() == "exit":
        print("Program incheiat.")
        break

    try:
        numar = int(intrare)
        analizeaza_numar(numar)
    except ValueError:
        print("Eroare: Trebuie sa introduci un numar INTREG (fara litere sau virgula)!")