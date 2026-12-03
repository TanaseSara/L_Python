def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


while True:
    print("\n--- CONVERTOR TEMPERATURA ---")
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    print("3. Iesire")

    optiune = input("Alege o optiune (1/2/3): ")

    if optiune == "3":
        print("La revedere!")
        break

    if optiune not in ["1", "2"]:
        print("Optiune invalida! Alege 1, 2 sau 3.")
        continue

    try:
        temp = float(input("Introdu valoarea temperaturii: "))

        if optiune == "1":
            if temp < -273.15:
                print("Atentie: Temperatura este sub zero absolut (-273.15°C)!")
            rezultat = celsius_to_fahrenheit(temp)
            print(f"Rezultat: {temp:.2f}°C = {rezultat:.2f}°F")

        elif optiune == "2":
            if temp < -459.67:
                print("Atentie: Temperatura este sub zero absolut (-459.67°F)!")
            rezultat = fahrenheit_to_celsius(temp)
            print(f"Rezultat: {temp:.2f}°F = {rezultat:.2f}°C")

    except ValueError:
        print("Eroare: Te rog sa introduci un numar valid (ex: 23.5)!")