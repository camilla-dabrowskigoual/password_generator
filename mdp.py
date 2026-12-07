import hashlib
import os 
import json
# def longeur():
#     cpt = 0
#     for i in mdp :
#         cpt +=1 
#     print(cpt)

# longeur()
# def majuscule():
#     contient_maj = False
#     for i in mdp :
        
#         if i.isupper():
#             contient_maj = True
#             break
#     if contient_maj == True :
#         print(mdp)
#     else :
#         print("veuillez choisir au moins une majuscule")
# majuscule()
# def miniscule():
#     contient_min = False
#     for i in mdp :
        
#         if i.islower():
#             contient_min = True
#             break
#     if contient_min == True :
#         print(mdp)
#     else :
#         print("veuillez choisir au moins une miniscule")
# min()
# def nombre():
#     contient_nmb = False
#     for i in mdp :
#         if  i.isdigit():
#             contient_nmb = True
#             break 
#     if contient_nmb == True :
#         print(mdp)
#     else :
#         print("veuillez choisir un mdp avec un nombre ")
# nombre()
# def carac_spec():
#     contient_carac = False
#     for i in mdp :
#         if not i.isalnum():
#             contient_carac = True
#             break
#     if contient_carac ==  True :
#         print(mdp)
#     else :
#         print("veuillez choisir un carac special")
# carac_spec()

def hash(mdp):
     return hashlib.sha256(mdp.encode("utf-8")).hexdigest()

     
def demander_mdp():
    continuer = True
    while continuer :
        mdp = str(input("Entrez votre mdp : "))
        contient_maj = False
        contient_min = False
        contient_nmb = False
        contient_carac = False

        for i in mdp :
            if i.isupper():
                contient_maj = True
            if i.islower():
                contient_min = True
            if i.isdigit():
                contient_nmb = True
            if not i.isalnum():
                contient_carac = True
        if  len(mdp) < 8 :
                    print("au moins 8 caractere")
        if not contient_maj:
            print("veuillez chosir au moins une majuscule")
        if not contient_min :
            print("veuillez choisir au moins une minisucule")
        if not contient_nmb :
            print("veuillez choisir au moins un nombre")
        if not contient_carac :
            print("veuillez choisir au moins un carac speciale")
        if  len(mdp) >= 8 and contient_carac and contient_nmb and contient_min and contient_maj :
            empreinte = hash(mdp)
            print("votre mot de passe a ete enregistré ")
            continuer = False
            return empreinte
def sauvegarder_dans_json(identifiant, empreinte, nom_fichier="utilisateur.json"):
  # 1. Charger les données existantes si le fichier existe
  if os.path.exists(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
      try:
        donnees = json.load(fichier)
      except json.JSONDecodeError:
        donnees = (
            {}
        )  # Sécurité si le fichier existe mais est vide ou corrompu
  else:
    donnees = {}

  # 2. Ajouter ou mettre à jour l'utilisateur
  donnees[identifiant] = empreinte

  # 3. Écrire les données mises à jour dans le fichier JSON
  with open(nom_fichier, "w", encoding="utf-8") as fichier:
    json.dump(donnees, fichier, indent=4, ensure_ascii=False)
     
utilisateur = input("Entrez votre nom d'utilisateur : ")
resultat = demander_mdp()
sauvegarder_dans_json(utilisateur, resultat)
print("Hash généré et sauvegardé :", resultat)