#!/bin/bash

if [ ! -f "$1" ]; then
	echo "Erreur le fichier $1 n'existe pas."
	exit 1
fi 


PAS="$2"
if [ -z "$2" ]; then
	echo "Le pas n'étant pas renseigné, nous prendrons la valeur par défaut qui est 10"
	PAS=10 
else
	if [ "$2" -eq 0 ]; then
        	echo "Le pas ne peut pas prendre 0 comme valeur, nous prendrons la valeur par défaut qui est 10"
        	PAS=10
	fi
fi


python3 intensite.py "$1" "$PAS"
