#!/usr/bin/env python
from operator import itemgetter
import sys

current_word = None
current_count = 0

# L'entrée vient de STDIN (données déjà triées par clé par Hadoop)
for line in sys.stdin:
    line = line.strip() 

    # Sépare la ligne sur la première tabulation (\t) pour obtenir (mot, compte)
    try:
        word, count = line.split('\t', 1)
    except ValueError:
        # Ignore les lignes mal formatées
        continue

    # Convertit le compte (initialement une chaîne de caractères) en entier
    try:
        count = int(count)
    except ValueError:
        # Ignore les lignes où le compte n'est pas un nombre
        continue

    # Hadoop garantit que les mêmes clés (mots) arrivent consécutivement
    if current_word == word:
        current_count += count
    else:
        # Si la clé change, on a terminé le traitement du mot précédent
        if current_word:
            # Écrit le résultat final pour le mot précédent
            print('%s\t%s' % (current_word, current_count))
            
        # Démarre le comptage pour le nouveau mot
        current_count = count
        current_word = word

# Sortie du dernier mot traité (car la boucle se termine avant d'écrire la dernière clé)
if current_word == word:
    print('%s\t%s' % (current_word, current_count))