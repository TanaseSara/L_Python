def calculeaza_nota(scor):
    if scor >= 90:
        return "A", "Excelent! Ai promovat cu calificativ maxim."
    elif scor >= 80:
        return "B", f"Foarte bine! Mai aveai nevoie de {90 - scor:.1f} puncte pentru nota A."
    elif scor >= 70:
        return "C", f"Bine! Mai aveai nevoie de {80 - scor:.1f} puncte pentru nota B."
    elif scor >= 60:
        return "D", f"Suficient (Promovat). Mai aveai nevoie de {70 - scor:.1f} puncte pentru nota C."
    else:
        return "F", f"Nepromovat. Mai aveai nevoie de {60 - scor:.1f} puncte pentru nota D."


while True:
    intrare = input("\nIntrodu scorul procentual (0-100) sau 'exit' pentru iesire: ")

    if intrare.lower() == "exit":
        print("Program incheiat.")
        break

    try:
        scor = float(intrare)

        if scor < 0 or scor > 100:
            print("Eroare: Scorul trebuie sa fie cuprins intre 0 si 100!")
            continue

        nota, mesaj = calculeaza_nota(scor)
        print(f"-> Scor: {scor:.2f}% | Nota: {nota}")
        print(f"-> {mesaj}")

    except ValueError:
        print("Eroare: Te rog sa introduci o valoare numerica valida!")