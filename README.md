# Spectre de photoluminescence : fenêtres de longueurs d'onde

Projet HAI724I (Système), Université de Montpellier.
Auteurs : BELALEM Anis et ANATO Dieunedort

## Objectif

À partir d'un spectre de photoluminescence (intensité mesurée en fonction de la
longueur d'onde), le programme range les mesures par fenêtres de longueurs
d'onde, affiche des statistiques pour chaque fenêtre, puis trace l'intensité
sur un intervalle choisi par l'utilisateur.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `main.sh` | Vérifie le fichier donné en argument, met 10 comme pas par défaut, lance `intensite.py` |
| `intensite.py` | Lit le spectre, construit le dictionnaire de fenêtres, affiche les statistiques |
| `recherche_plot.py` | Demande les bornes de l'intervalle, vérifie la saisie et trace la courbe |
| `Spectre_photoluminescence.txt` | Données de départ |

## Prérequis

- Python 3
- matplotlib : `sudo apt install python3-matplotlib` (il s'agit de la commande d'installation 
de la bibliothèque matplotlib )

## Utilisation

```bash
chmod +x main.sh
./main.sh Spectre_photoluminescence.txt        # fenêtres de 10 nm (par défaut)
./main.sh Spectre_photoluminescence.txt 5      # fenêtres de 5 nm
```

Le programme affiche d'abord, pour chaque fenêtre : les valeurs, le nombre de
mesures, le minimum, la moyenne et le maximum. Il demande ensuite si l'on veut
choisir un intervalle précis (`oui` / `non`). Dans le cas du `oui`, il demande
la borne inférieure et la borne supérieure, puis trace la courbe.

## Principe

Un dictionnaire associe à chaque fenêtre (par exemple 800 pour 800-810 nm) la
liste triée des intensités mesurées dans cette fenêtre. Les statistiques
(minimum, moyenne, maximum) se lisent directement sur ces listes.

## Contrôles de saisie

- le pas donné à `main.sh` vaut 10 s'il n'est pas renseigné ;
- le fichier donné en argument doit exister et être régulier ;
- les bornes doivent être des nombres positifs, et la borne inférieure doit être
  plus petite que la borne supérieure.

## Exemple de résultat

Pour les longueurs d'onde allant de 300 à 1000 par exemple, on obtient le résultats suivant :

![Spectre de photoluminescence, intervalle 300-1000 nm](graphique1.png)


