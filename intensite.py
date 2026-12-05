import os, sys, recherche_plot
fichier=sys.argv[1]
if len(sys.argv)>2:
        pas=int(sys.argv[2])
else:
        pas=10
#creation des listes
longueur=[]
intensite=[]
with open(fichier,"r") as fd:
        for ligne in fd:
                ligne=ligne.strip()
                #ignorer l'en tete
                if ligne == "" or ligne.startswith("#") or ligne.startswith(">"):
                        continue
                        #ajouter les valeurs aux listes
                else:
                        ligne=ligne.split()
                        longueur.append(float(ligne[0]))
                        intensite.append(float(ligne[1]))
#creation du dictionnaire
spectre = {}
#creation des clefs
for clef in range(int((min(longueur)//pas)*pas), int((max(longueur)//pas)*pas)+pas, pas):
        spectre[clef]=[]
        #ajouter les intensités
        for i in range(len(longueur)):
                if longueur[i] >= clef and longueur[i]<(clef+pas):
                        spectre[clef].append(intensite[i])
        spectre[clef].sort()
#affichage des resultats
for clef in spectre:
        if len(spectre[clef]) > 0:
                print("Les valeurs dans la fenêtre ",clef, ":", spectre[clef])
                print("Nombre de données : ",len(spectre[clef]))
                print("Minimum = ",spectre[clef][0])
                print("Moyenne : ",sum(spectre[clef])/len(spectre[clef]))
                print("Maximum = ",spectre[clef][-1],"\n")
        else:
                print("La fenêtre ",clef," est vide")
#input des valeurs
reponse=input("Voulez vous choisir un intervalle précis ? oui/non \n")


while reponse !="oui" and reponse !="non" :
	print("Votre réponse doit être 'oui' ou 'non' (en miniscule) \n")
	reponse = input()

if reponse=="oui":
        #appeler la fonction dans recherche_plot.py
        recherche_plot.traitement(longueur, intensite, spectre)

