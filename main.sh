#!/bin/bash

if [ ! -f "$1" ]; then
	echo "Erreur le fichier $1 n'existe pas."
	exit 1
fi 


PAS="$2"
if [ -z "$2" ]; then
	echo "Le pas n'étant pas renseigné, nous prendrons la valeur par défaut qui est 10"
	PAS=10 
fi 



python3 intensite.py "$1" "$PAS"
