def factorial(n):
    if n < 0:
        raise ValueError("Factorialul nu este definit pentru numere negative!")
    rezultat = 1
    for i in range(2, n + 1):
        rezultat *= i
    return rezultat


while True:
    intrare = input("\nIntrodu un numar intreg pozitiv (sau 'exit'): ")
    if intrare.lower() == "exit":
        print("Program incheiat.")
        break

    try:
        n = int(intrare)
        print(f"{n}! = {factorial(n)}")
    except ValueError as e:
        print(f"Eroare: {e if 'negativ' in str(e) else 'Introdu un numar intreg valid!'}")