#On demande un mot de passe à l'utilisateur
password = input("Veuillez entrer votre mot de passe : ")


#On vérifie que le mot de passe respecte les règles
def checking(password):
    erreurs = []

#On vérifie qu'il a bien au moins 8 caractères
    if len(password) < 8 :
        erreurs.append("8 caractères") 

#On vérifie qu'il a bien au moins une lettre majuscule
    if not ("A" in password or "B" in password or "C" in password or "D" in password or "E" in password or "F" in password or "G" in password or "H" in password or "I" in password or "J" in password or "K" in password or "L" in password or "M" in password or "N" in password or "O" in password or "P" in password or "Q" in password or "R" in password or "S" in password or "T" in password or "U" in password or "V" in password or "W" in password or "X" in password or "Y" in password or "Z" in password):
        erreurs.append("une lettre majuscule")

#On vérifie qu'il a bien au moins une lettre minuscule
    if not ("a" in password or "b" in password or "c" in password or "d" in password or "e" in password or "f" in password or "g" in password or "h" in password or "i" in password or "j" in password or "k" in password or "l" in password or "m" in password or "n" in password or "o" in password or "p" in password or "q" in password or "r" in password or "s" in password or "t" in password or "u" in password or "v" in password or "w" in password or "x" in password or "y" in password or "z" in password):
        erreurs.append("une lettre minuscule")

#On vérifie qu'il a bien au moins un chiffre
    if not ("0" in password or "1" in password or "2" in password or "3" in password or "4" in password or "5" in password or "6" in password or "7" in password or "8" in password or "9" in password):
        erreurs.append("un chiffre")

#On vérifie qu'il a bien au moins un caractère spécial parmi ! @ # $ % ^ & *
    if not ("!" in password or "@" in password or "#" in password or "$" in password or "%" in password or "^" in password or "&" in password or "*" in password) :
        erreurs.append("un caractère spécial (! @ # $ % ^ & *)")

#Si aucune erreur : message de validation
    if len(erreurs)==0 :
        print("le mot de passe est correct")

    return erreurs

#Si erreur : boucle où on affiche un message d'erreur et où on redemande le mot de passe
while len(checking(password))!=0:
    print("Le mot de passe doit contenir encore au moins", end=" ")
    print(*checking(password), sep=", ") #Si invalide : message d'erreur
    password = input("Veuillez entrez un autre mot de passe : ") #On redemande le mot de passe en cas d'erreur


# Si valide : on cripte le message  à l’aide de la librairie hashlib et en utilisant l’algorithme de hachage SHA-256
# On ajoute le mot de passe dans un fichier JSON : on doit pouvoir afficher les mots de passe et en ajouter de nouveau
# On compare les mots de passe pour vérifier que les mots de passe ne sont pas les mêmes 


    





