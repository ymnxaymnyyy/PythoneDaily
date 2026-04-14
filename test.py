composant = []

while True:
    print("\n--- Fonctionnalités à implémenter ---")
    print("1. Ajouter un nouveau composant (tuple)")
    print("2. Afficher tous les composants")
    print("3. Modifier la quantité d'un composant")
    print("4. Retirer un composant")
    print("5. Quitter")

    choix = int(input("Choisissez un choix : "))

    if choix == 1:
        code = int(input("Code : "))
        nom = input("Nom : ")
        quantite = int(input("Quantité : "))
        composant.append((code, nom, quantite))

    elif choix == 2:
        if len(composant) == 0:
            print("Liste vide !")
        else:
            for i in range(len(composant)):
                print(i, composant[i])

    elif choix == 3:
        index = int(input("Entrer l'index : "))
        nouveau = int(input("Entrer la nouvelle quantité : "))
        if 0 <= index < len(composant):
            code, nom, quantite = composant[index]
            composant[index] = (code, nom, nouveau)

    elif choix == 4:
        index = int(input("Entrer l'index : "))
        if 0 <= index < len(composant):
            composant.pop(index)

    elif choix == 5:
        break