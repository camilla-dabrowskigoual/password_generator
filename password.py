#1ERE PARTIE : ENTRÉE MOT DE PASSE ET VERIFICATION


#L'utilisateur rentre un mot de passe :
password = input("Veuillez entrer votre mot de passe :")

#Réalisation des vérifications sur le mot de passe entré :

def checking(password) :
    erreur=[]

    #On vérifie la longueur du mot de passe : au moins 8 caractères :
    if not len(password)>= 8 :
        erreur.append("8 caractères")

    #On vérifie que le mot de passe contient au moins une lettre majuscule :
    if not ("A" in password or "B" in password or "C" in password or "D" in password or "E" in password or "F" in password or "G" in password or "H" in password or "I" in password or "J" in password or "K" in password or "L" in password or "M" in password or "N" in password or "O" in password or "P" in password or "Q" in password or "R" in password or "S" in password or "T" in password or "U" in password or "V" in password or "W" in password or "X" in password or "Y" in password or "Z" in password):
        erreur.append("une lettre majuscule")

    #On vérifie que le mot de passe contient au moins une lettre minuscule :
    if not ("a" in password or "b" in password or "c" in password or "d" in password or "e" in password or "f" in password or "g" in password or "h" in password or "i" in password or "j" in password or "k" in password or "l" in password or "m" in password or "n" in password or "o" in password or "p" in password or "q" in password or "r" in password or "s" in password or "t" in password or "u" in password or "v" in password or "w" in password or "x" in password or "y" in password or "z" in password):
        erreur.append("une lettre minuscule")

    #On vérifie que le mot de passe contient au moins un chiffre :
    if not ("0" in password or "1" in password or "2" in password or "3" in password or "4" in password or "5" in password or "6" in password or "7" in password or "8" in password or "9" in password):
        erreur.append("un chiffre")

    #On vérifie qu'il n'y a pas de caractères spéciaux indésirables :
    if ("?" in password or "~" in password or "{" in password or "}" in password or "[" in password or "]" in password or "(" in password or ")" in password or "." in password or ";" in password or "-" in password or "_" in password or "," in password or "|" in password or "£" in password or "'" in password or "ç" in password or "=" in password):
        erreur.append("un caractère spécial uniquement parmi cette liste : ! @ # $ % ^ & *")

    #S'il n'y a pas de caractère spécial indésirable, on vérifie que le mot de passe contient au moins un caractère spécial parmi la liste souhaitée (!@#$%^&*) :
    elif not ("!" in password or "@" in password or "#" in password or "$" in password or "%" in password or "^" in password or "&" in password or "*" in password):
        erreur.append("un caractère spécial (!@#$%^&*)")

    return(erreur)

#Si le code est invalide : on fait une boucle
while len(checking(password)) !=0 :
    print("Le mot de passe doit contenir encore au moins ", end= "")
    print(*checking(password), sep=", ")
    password = input("Veuillez entrer votre mot de passe :")

#On affiche un message de validation si le code est bon
if len(checking(password))==0 :
    print("Le mot de passe est correct !")


#2E PARTIE : ON HACHE LE MOT DE PASSE

def hashing (password) :

    #On importe la bibiliothèque hashlib (pour pouvoir utiliser des fonctions comme sha256()):
    import hashlib  

    #On hache le mot de passe avec SHA-256 :
    password_hashed = hashlib.sha256(password.encode()) #On utilise encode() car password est une chaîne de caractères, sha256 ne peut pas traiter une chaîne de cractères seulement des octets donc on utilise encode() pour convertir le texte en octets.

    #Pour rendre le resultat du hachage lisible on utiliser .hexdigest() :
    password_json = password_hashed.hexdigest()
    print("Le mot de passe haché est : ", password_json)

    return(password_json)

password_json = hashing(password)


#3E et 4E PARTIE : STOCKAGE DU MOT DE PASSE HACHÉ DANS JSON ET VERIFICATION DE SON EXISTENCE

def stock_and_check (password_json):

    #On importe la bibliothèque JSON :
    import json

    #On a crée manuellement un fichier all_passwords.json sur VScode, on l'ouvre en mode lecture (r) :
    fichier = open("all_passwords.json", "r")

    #On récupère les mots de passe qu'il y a dans le fichier all_passwords.json qu'on a ouvert en mode lecture (json.load crée une copie de la liste) :
    a = json.load(fichier)

    #On ferme le fichier :
    fichier.close()

    if password_json in a :
        print("Ce mot de passe existe déjà")
    else :
        #On ajoute un nouveau mot de passe à la liste des mots de passe existants :
        a.append(password_json)

        #on ouvre le fichier all_passwords.json en mode écriture (le mode "w" permet d'effacer ce qu'il y a dans le fichier all_passwords) :
        fichier = open("all_passwords.json", "w")

        #on enregistre notre liste de tous les mots de passe avec celui qu'on a ajouté dans le fichier all_passwords.json (json.dump enregistre):
        json.dump(a, fichier) #a = ce que'on veut enregistrer, fichier = où on veut enregistrer.

        #on ferme le fichier all_passwords.json :
        fichier.close()

        print("Le mot de passe a bien été enregistré !")
    
stock_and_check(password_json)

    










