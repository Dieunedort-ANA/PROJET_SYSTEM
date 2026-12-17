import os, sys,matplotlib.pyplot as mat

def demander_borne(message):
	texte = input(message)
	while not texte.replace(".","", 1).isdigit() :
		print("Veuillez entrer un nombre positif (exemple : 500 ou 500.50)")
		texte = input(message)
	return float(texte)

def traitement(longueur, intensite, spectre):
	borneInf = demander_borne("Donner la borne inférieur: ")
	borneSup = demander_borne("Donner la borne supérieur: ")
	while borneInf >= borneSup :
		print("La borne inférieur doit être inférieur à la born supérieur.")
		borneInf = demander_borne("Donner la borne inférieur: ")
		borneSup = demander_borne("Donner la borne supérieur: ")

	mat.plot(longueur, intensite, "navy")
	mat.xlim(borneInf, borneSup)
	mat.xlabel("longueur d'onde (nm)")
	mat.ylabel("intensité")
	mat.title("Courbe des intensité en fonction des longueurs d'ondes")
	mat.legend()
	mat.show()
