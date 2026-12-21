
from contact import Contact
from carnet import Carnet

# Création du carnet
carnet = Carnet()

# Création des contacts
c1 = Contact("Alice Dupont", "0612345678", "alice@example.com")
c2 = Contact("Bob Martin", "0698765432", "bob@example.com")

# Ajouter les contacts
carnet.ajouter(c1)
carnet.ajouter(c2)

# Afficher l'initiale
print("Initiale :", c1.initiale)

# Rechercher un contact
resultats = carnet.chercher("ali")
print("Résultats :", resultats)

# Afficher le nombre de contacts
print("Nombre de contacts :", len(carnet))
