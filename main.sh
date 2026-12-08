#!/bin/bash

if [ ! -f "$1" ]; then
	echo "Erreur le fichier $1 n'existe pas."
	exit 1
fi 


#paramétre vide
if [ -z "$2" ]; then
    echo "Pas non renseigné, valeur par défaut : 10"
    PAS=10

#$2 doit prendre un nombre entier
elif ! [[ "$2" =~ ^[0-9]+$ ]]; then
    echo "Erreur : le pas doit être un nombre entier"
    exit 1

#si $2 = 0
elif [ "$2" -eq 0 ]; then
    echo "Le pas ne peut pas être égal à 0, valeur par défaut : 10"
    PAS=10

#si tout va bien
else
    PAS="$2"
fi


python3 intensite.py "$1" "$PAS"
