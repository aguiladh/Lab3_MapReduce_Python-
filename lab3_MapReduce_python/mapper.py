#!/usr/bin/env python
import sys

# input comes from standard input STDIN
for line in sys.stdin:
    line = line.strip()  # Supprime les espaces blancs en début/fin
    
    # Correction : Convertir la ligne en minuscules et la nettoyer
    line = line.lower()
    
    # Split la ligne en mots (utilise l'espace comme délimiteur par défaut)
    words = line.split()  
    
    for word in words:
        # Écrit la paire <mot\t1> sur la sortie standard STDOUT
        # Le séparateur tab (\t) est crucial pour que Hadoop le reconnaisse comme une paire clé-valeur
        print('%s\t%s' % (word, 1))