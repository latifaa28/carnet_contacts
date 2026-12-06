# Carnet de contacts

import json


def charger_contacts():
    try:
        with open("contacts.json", "r") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return []


def sauvegarder_contacts():
    with open("contacts.json", "w") as fichier:
        json.dump(contacts, fichier, indent=4)


contacts = charger_contacts()


def afficher_menu():
    print("\n===== CARNET DE CONTACTS =====")
    print("1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Rechercher un contact")
    print("4. Supprimer un contact")
    print("5. Modifier un contact")
    print("6. Quitter")


def ajouter_contact():
    nom = input("Nom : ")
    telephone = input("Telephone : ")
    email = input("Email : ")

    contact = {
        "nom": nom,
        "telephone": telephone,
        "email": email
    }

    contacts.append(contact)
    sauvegarder_contacts()
    print("Contact ajoute avec succes !")


def afficher_contacts():
    if len(contacts) == 0:
        print("Aucun contact.")
    else:
        for contact in contacts:
            print("--------------------")
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])


def rechercher_contact():
    nom_recherche = input("Entrer le nom a rechercher : ")

    trouve = False

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche.lower():
            print("Contact trouve :")
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])
            trouve = True

    if not trouve:
        print("Contact introuvable.")


def supprimer_contact():
    nom_supprimer = input("Entrer le nom du contact a supprimer : ")

    for contact in contacts:
        if contact["nom"].lower() == nom_supprimer.lower():
            contacts.remove(contact)
            sauvegarder_contacts()
            print("Contact supprime avec succes !")
            return

    print("Contact introuvable.")


def modifier_contact():
    nom_modifier = input("Entrer le nom du contact a modifier : ")

    for contact in contacts:
        if contact["nom"].lower() == nom_modifier.lower():
            contact["telephone"] = input("Nouveau telephone : ")
            contact["email"] = input("Nouvel email : ")
            sauvegarder_contacts()
            print("Contact modifie avec succes !")
            return

    print("Contact introuvable.")


def menu():
    while True:
        afficher_menu()

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_contact()
        elif choix == "2":
            afficher_contacts()
        elif choix == "3":
            rechercher_contact()
        elif choix == "4":
            supprimer_contact()
        elif choix == "5":
            modifier_contact()
        elif choix == "6":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


menu()
