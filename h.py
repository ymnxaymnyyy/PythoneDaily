import string                 # utilisé pour générer des ensembles de caractères (lettres, chiffres…)
import random                 # contient des fonctions pour choix aléatoire

password_robot = []
password_humain = []

name = input("entrer votre nom : ")
age = int(input("entrer votre age : "))

if age >= 18:
    cin = input("donner votre CIN :\t")    # \t katdir tab (espace)

    if len(cin) < 6:
        print("error , entrer un cin juste !!")
    else:
        print("👍😁")
        print("--------------------------------")
        print("les choix :")
        print("1 - entrer votre propre mot de passe ")
        print("2 - generer un mot de passe par le robot ")
        print("--------------------------------")

        choix = input("choisissez un choix :\t")

        if choix == "2":
            characters = string.ascii_letters + string.digits

            longueur = int(input("entrer la longueur de votre mot de passe :"))

            mot_de_passe = "".join(random.choice(characters) for _ in range(longueur))
            # random.choice(caracteres) kat choisy random charact men liste
            # "".join katjme3 les caractères f string wahed bla espaces
            # for _ in range(longueur) kat3awed l'opération 3la 7ssab longueur

            print("votre mot de passe est :\t", mot_de_passe)

            password_robot.append(mot_de_passe)
            # append katzid mot de passe f liste password_robot

        elif choix == "1":
            motdepasse = input("entrer votre mot de passe :\t")

            if len(motdepasse) >= 8:
                print("votre mot de passe est :", motdepasse)
                password_humain.append(motdepasse)
                # ajoute mot de passe f liste dyal humain
            else:
                print("mot de passe court ( < 8 )")

        else:
            print("ce choix n'est pas disponible !")

else:
    print("Vous n'avez pas accès pour créer un mot de passe")

print("Mots de passe par robot :", password_robot)
print("Mots de passe humain :", password_humain)