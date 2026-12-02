import os, sys
#definir la fonction à appeler dans recherche_plot
def lecture(fichier, pas):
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
        #renvoyer les données
        return longueur, intensite, spectre
##################################################################################################
#partie executable qu'en terminal
if __name__ == "__main__":
        fichier=sys.argv[1]
        if len(sys.argv)>2:
                pas=int(sys.argv[2])
        else:
                pas=10
        #appel de la fonction lecture
        longueur, intensite, spectre = lecture(fichier, pas)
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
