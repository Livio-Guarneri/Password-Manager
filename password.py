import json
from pathlib import Path
import secrets
import string
import hashlib
from cryptography.fernet import Fernet
import base64


def showOption():
    print("1. Ajouter Mot de passe")
    print("2. Voir tous les mots de passe")
    print("3. Voir le mot de passe d'une application")
    print("4. Supprimer tous les mots de passe")
    print("5. Supprimer le mot de passe d'une application")
    print("6. Générer un mot de passe aléatoire")
    print("7. Score de mot de passe")
    print("8. Renomer une application")
    print("9. Nombre total d'application")
    print("10. Quitter")
    print("")

    while True:
        n = input("Entrée votre choix: ")
        print("")

        try:
            n = int(n)
            if n >= 1 and n <= 10:
                return n
            else:
                print("Le nombre doit etre entre 1 et 10")
                print("")
        except ValueError:
            print("La valeur doit etre un nombre")
            print("")

def ajouterMdp(listeMdp, key):
    while True:
        appli = input("Application: ").strip()
        print("")
        if appli == "":
            print("L'application ne peut pas être vide")
            print("")
        else:
            break
    while True:
        mdp = input("Mot de passe: ").strip()
        print("")
        if mdp == "":
            print("Le mot de passe ne peut pas être vide")
            print("")
        else:
            break

    for dic in listeMdp:
        if dic["appli"].lower() == appli.lower():
            dic["mdp"] = key.encrypt(mdp.encode("utf-8")).decode("utf-8")
            print(f"Le mot de passe de {appli} à été changé avec le nouveau entrée")
            print("")
            return

    listeMdp.append({
        "appli": appli,
        "mdp": key.encrypt(mdp.encode("utf-8")).decode("utf-8")
    })
    print(f"Le mot de passe de {appli} à bien été ajouté")
    print("")

def showMdp(listeMdp, key):
    if len(listeMdp) == 0:
        print("Il n'y a aucun mot de passe")
        print("")
        return
    trie = sorted(listeMdp, key=lambda d: d["appli"].lower())
    print("------------------")
    for dic in trie:
        print(f"{dic['appli']}: {key.decrypt(dic['mdp'].encode("utf-8")).decode("utf-8")}")
    print("------------------")
    print("")

def appliExiste(listeMdp, appli):
    for app in listeMdp:
        if app["appli"].lower() == appli.lower():
            return True
    return False

def showUniqMdp(listeMdp, key):
    if len(listeMdp) == 0:
        print("Il n'y a aucun mot de passe")
        print("")
        return
    appli = input("Entrée le nom de l'application dont vous voulez le mot de passe: ")
    print("")

    if appliExiste(listeMdp, appli):
        for app in listeMdp:
            if app["appli"].lower() == appli.lower():
                print(f"Le mot de passe de {appli} est {key.decrypt(app['mdp'].encode("utf-8")).decode("utf-8")}")
                print("")
                return
    else:
        print("L'appli n'existe pas dans vos application encodé")
        print("")

def supAllMdp(listeMdp):
    while True:
        conf = input("Etes vous sur (o/n)? ")
        if conf.lower() == "o" or conf.lower() == "oui" or conf.lower() == "y" or conf.lower() == "yes":
            listeMdp.clear()

            print("Tous les mots de passes on été supprimé")
            print("")
            return
        elif conf.lower() == "n" or conf.lower() == "non" or conf.lower() == "no":
            print("Vos mot de passes n'ont pas été supprimé")
            print("")
            return
        else:
            print("Veuillez entrée oui ou non")
            print("")

def supMdp(listeMdp):
    while True:
        appli = input("Entrée le nom de l'application dont vous voulez supprimé le mot de passe: ")
        print("")

        if appliExiste(listeMdp, appli):
            for app in listeMdp:
                if app["appli"].lower() == appli.lower():
                    listeMdp.remove(app)
                    print(f"Le mot de passe de {appli} à bien été supprimé")
                    print("")
                    return
        else:
            print("L'appli n'existe pas dans vos application encodé")
            print("")

def saveData(listeMdp):
    with open("données.json", "w", encoding="utf-8") as fichier:
        json.dump(listeMdp, fichier, indent=4, ensure_ascii=False)

def recupData():
    file = Path("données.json")
    if not file.exists():
        return []
    try:
        with open("données.json", "r", encoding="utf-8") as fichier:
            data = json.load(fichier)
            if isinstance(data, list):
                return data
            else:
                return []
    except json.JSONDecodeError:
        return []

def motScore(mot=""):
    if mot == "":
        while True:
            mot = input("Entrée le mot de passe à testé: ").strip()
            print("")
            if mot == "":
                print("Le mot de passe ne peut être une chaine vide")
                print("")
            else:
                break
    minuscule = string.ascii_lowercase
    majuscule = string.ascii_uppercase
    chiffres = string.digits
    speChar = string.punctuation
    types = []
    score = 0
    categorie = 0
    if len(mot) <= 5:
        score += 0
    elif len(mot) == 6 or len(mot) == 7:
        score = 10
    elif len(mot) >= 8 and len(mot) <= 11:
        score = 20
    elif len(mot) >= 12 and len(mot) <= 15:
        score = 30
    else:
        score = 40

    for char in mot:
        if char in majuscule and "maj" not in types:
            score += 15
            types.append("maj")
            categorie += 1
        elif char in minuscule and "min" not in types:
            score += 15
            types.append("min")
            categorie += 1
        elif char in chiffres and "c" not in types:
            score += 15
            types.append("c")
            categorie += 1
        elif char in speChar and "s" not in types:
            score += 15
            types.append("s")
            categorie += 1

    if categorie == 1:
        score -= 45
    elif categorie == 2:
        score -= 25
    elif categorie == 3:
        score -= 10

    if score <= 0:
        print("Tres Faible")
        print("Score: 0/100")
        print("")
        return 0
    elif score >= 0 and  score <= 19:
        print("Tres Faible")
        print(f"Score: {score}/100")
        print("")
        return score
    elif score >= 20 and score <= 39:
        print("Faible")
        print(f"Score: {score}/100")
        print("")
        return score
    elif score >= 40 and score <= 59:
        print("Moyen")
        print(f"Score: {score}/100")
        print("")
        return score
    elif score >= 60 and score <= 79:
        print("Fort")
        print(f"Score: {score}/100")
        print("")
        return score
    else:
        print("Tres Fort")
        print(f"Score: {score}/100")
        print("")
        return score

def genMdp():
    letters = string.ascii_letters
    chiffres = string.digits
    speChar = string.punctuation

    alphabet = letters + chiffres + speChar
    pwd = ""
    while True:
        lenMdp = input("Entrée la longueur du mot de passe voulu (8 caractère recommandé): ")
        print("")
        try:
            lenMdp = int(lenMdp)
            if lenMdp <= 0:
                print("La longeur ne peut pas être 0 ou inférieur")
                print("")
            else:
                for i in range(lenMdp):
                    pwd += secrets.choice(alphabet)

                print(f"Le mot de passe est {pwd}")
                print("")
                motScore(pwd)
                print("")
                return pwd
        except ValueError:
            print("La longeur doit etre un entier")
            print("")

def renameApp(listeMdp):
    if len(listeMdp) == 0:
        print("Aucune application stocker. Il n'y a rien a renomer")
        print("")
        return
    app = input("Entrée le nom de l'application que vous voulez renomer: ")
    print("")

    if appliExiste(listeMdp, app):
        while True:
            newApp = input("Entrée le nouveau nom de l'application que vous voulez: ").strip()
            print("")
            if newApp == "":
                print("Le nom de l'application ne peut pas être vide")
                print("")
            elif appliExiste(listeMdp, newApp):
                print("Le nom de cette application est déja utilisé veuillez en choisir un autre")
                print("")
            else:
                for appli in listeMdp:
                    if appli["appli"].lower() == app.lower():
                        appli["appli"] = newApp
                        print(f"L'application {app} à bien été renomé en {newApp}")
                        print("")
                        return
    else:
        print("L'application n'existe pas")
        print("")
        return

def totalApp(listeMdp):
    print(f"Il y a {len(listeMdp)} application")
    print("")

def passwordMaster():
    file = Path("master.json")
    if not file.exists() or file.stat().st_size == 0:
        while True:
            password = input("Créer votre mot de passe maître: ").strip()
            print("")
            if password == "":
                print("Le mot de passe ne peut pas etre une chaine vide")
                print("")
            else:
                confPassword = input("Confirmez votre mot de passe maître: ").strip()
                print("")
                if password == confPassword:
                    print("Votre mot de passe à bien été crée")
                    print("")
                    password = hashlib.sha256(password.encode("utf-8")).hexdigest()
                    key = hashlib.sha256(confPassword.encode("utf-8")).digest()
                    with open("master.json", "w", encoding="utf-8") as fichier:
                        json.dump(password, fichier, indent=4, ensure_ascii=False)
                    return True, base64.b64encode(key)
                else:
                    print("Vous n'avez pas entrée deux fois le meme mot de passe")
                    print("")
    try:
        with open("master.json", "r", encoding="utf-8") as fichier:
            data = json.load(fichier)
            if isinstance(data, str):
                tentative = 1
                while tentative <= 3:
                    mot = input("Entrée le mot de passe: ").strip()
                    print("")

                    if hashlib.sha256(mot.encode("utf-8")).hexdigest() == data:
                        key = hashlib.sha256(mot.encode("utf-8")).digest()
                        print("Accès autorisé")
                        print("")
                        return True, base64.b64encode(key)
                    else:
                        print("Mot de passe incorrecte")
                        print(f"Tentative {tentative}/3")
                        print("")
                        tentative += 1
                print("Vous avez encodé 3 mauvais mots de passes")
                print("Accès refusé")
                print("")
                return False, False
            else:
                print("Probleme d'accès (fichier corrompu)")
                print("Le mot de passe maître doit être recréé")
                print("Veuillez relancez le programme")
                print("")
                file.unlink(missing_ok=True)
                return False, False
    except json.JSONDecodeError:
        print("Le fichier master.json est corrompu.")
        print("Veuillez relancer le programme.")
        print("")

        file.unlink(missing_ok=True)
        return False
    
listeDeMdp = recupData()

value, key = passwordMaster()
if value:
    finalKey = Fernet(key)
    while True:
        n = showOption()
        if n == 1:
            ajouterMdp(listeDeMdp, finalKey)
            saveData(listeDeMdp)
        elif n == 2:
            showMdp(listeDeMdp, finalKey)
        elif n == 3:
            showUniqMdp(listeDeMdp, finalKey)
        elif n == 4:
            supAllMdp(listeDeMdp)
            saveData(listeDeMdp)
        elif n == 5:
            supMdp(listeDeMdp)
            saveData(listeDeMdp)
        elif n == 6:
            genMdp()
        elif n == 7:
            motScore()
        elif n == 8:
            renameApp(listeDeMdp)
            saveData(listeDeMdp)
        elif n == 9:
            totalApp(listeDeMdp)
        else:
            break