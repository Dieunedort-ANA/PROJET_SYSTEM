#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os, sys,matplotlib.pyplot as mat

def demander_borne(message):
	texte = input(message)
	while not texte.replace(".","", 1).isdigit() :
		print("Veuillez entrer un nombre positif (exemple : 500 ou 500.50)")
		texte = input(message)
	return float(texte)

def traitement(longueur, intensite, spectre):
    relance = "oui"
    while relance == "oui":
        borneInf = demander_borne("Donner la borne inférieure: ")
        borneSup = demander_borne("Donner la borne supérieure: ")
        while borneInf >= borneSup:
            print("La borne inférieure doit être inférieure à la borne supérieure.")
            borneInf = demander_borne("Donner la borne inférieure: ")
            borneSup = demander_borne("Donner la borne supérieure: ")

        mat.plot(longueur, intensite, "navy", label="Spectre")
        mat.xlim(borneInf, borneSup)
        mat.xlabel("longueur d'onde (nm)")
        mat.ylabel("intensité")
        mat.title("Courbe des intensités en fonction des longueurs d'onde")
        mat.legend()
        mat.show()

        relance = input("Voulez-vous faire d'autres mesures ? (oui ou non) : ")
        while relance != "oui" and relance != "non":
            print("Veuillez entrer 'oui' ou 'non' (en minuscules)")
            relance = input("Voulez-vous faire d'autres mesures ? (oui ou non) : ")