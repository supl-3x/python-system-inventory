# Python System Inventory

Petit inventaire système local, en lecture seule. Il produit un JSON versionné avec le système d’exploitation, l’architecture, la version de Python, le nombre de CPU logiques et l’espace disque du volume choisi.

## Démarrer

Python 3.10+ ; aucune dépendance externe.

~~~sh
python inventory.py
python inventory.py --disk-path .
python -m unittest -v
~~~

Sous Windows, utiliser `py -3` si la commande `python` n’est pas disponible. L’option `--disk-path` accepte un fichier ou un dossier existant du volume voulu. La sortie JSON arrive sur la sortie standard et peut être redirigée vers un fichier local. Code de sortie : 0 en cas de succès, 1 si le volume n’est pas accessible et 2 si les arguments sont invalides.

## Sortie fictive

Voir [examples/inventory.synthetic.json](examples/inventory.synthetic.json). Les tailles sont en octets, et une valeur inconnue peut être `null`. L’espace total n’est pas nécessairement la somme de l’espace utilisé et libre (par exemple, si le système réserve des blocs).

## Périmètre et confidentialité

Pas de réseau, d’écriture de fichier par l’outil ni de droits administrateur requis. Pas de nom de machine, de compte, d’IP, de numéro de série ni de chemin de disque dans le rapport. Relire le rapport avant de le partager : les informations matérielles restent propres à la machine. N’ajouter au dépôt que des exemples fictifs, jamais un rapport réel.

L’outil n’énumère pas les périphériques, logiciels, utilisateurs ou autres volumes. Pour maintenir la compatibilité des consommateurs JSON, modifier `schema_version` si la structure change de façon incompatible.
