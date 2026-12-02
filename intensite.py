import os, sys
fichier=sys.argv[1]
if len(sys.argv)>2:
        pas=int(sys.argv[2])
else:
        pas=10
longueur=[]
intensite=[]
with open(fichier,"r") as fd:
        for ligne in fd:
                ligne=ligne.strip()
                if ligne == "" or ligne.startswith("#") or lign>
                        continue
                else:
                        ligne=ligne.split()
                        longueur.append(float(ligne[0]))
                        intensite.append(float(ligne[1]))
spectre = {}
minClef=int((min(longueur)//pas)*pas)
maxClef=int((max(longueur)//pas)*pas)+pas
for clef in range(minClef, maxClef, pas):
        spectre[clef]=[]
        for i in range(len(longueur)):
                if longueur[i]>=clef and longueur[i]<(clef+pas):
                        spectre[clef].append(intensite[i])
        spectre[clef].sort()
for clef in spectre:
        if len(spectre[clef]) > 0:
                NbDonnees=len(spectre[clef])
                minimum=(min(spectre[clef]))
                moyenne=sum(spectre[clef])/len(spectre[clef])
                maximum=(max(spectre[clef]))
                print("Les valeurs dans la fenêtre ",clef, ":",>
                print("Nombre de données : ",NbDonnees)
                print("Minimum = ",minimum)
                print("Moyenne : ",moyenne)
                print("Maximum = ",maximum,"\n")
        else:
                print("La fenêtre est vide")
