import os, sys,matplotlib.pyplot as mat
def traitement(longueur, intensite, spectre):
	borneInf=float(input("Donnez la borne inférieure :"))
	borneSup=float(input("Donnez la borne supérieure :"))
	mat.plot(longueur, intensite, "navy")
	mat.xlim(borneInf, borneSup)
	mat.xlabel("longueur d'onde (nm)")
	mat.ylabel("intensité")
	mat.title("Courbe des intensité en fonction des longueurs d'ondes")
	mat.legend()
	mat.show()
