def is_palindrome(word):
    # Curatam spatiile si convertim la litere mici pentru o verificare corecta
    curat = "".join(ch.lower() for ch in word if ch.isalnum())
    return len(curat) > 0 and curat == curat[::-1]


while True:
    cuvant = input("\nIntrodu un cuvant (sau 'exit' pentru iesire): ")
    if cuvant.lower() == "exit":
        print("Program incheiat.")
        break

    if not cuvant.strip():
        print("Eroare: Te rog sa introduci un cuvant valid!")
        continue

    rezultat = is_palindrome(cuvant)
    if rezultat:
        print(f"True -> '{cuvant}' ESTE palindrom! (Inversul lui este '{cuvant[::-1]}')")
    else:
        print(f"False -> '{cuvant}' NU este palindrom. (Inversul lui este '{cuvant[::-1]}')")