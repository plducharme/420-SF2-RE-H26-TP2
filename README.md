# Travail Pratique 2

# Contexte
On vous demande de trier les éléments du tableau périodique selon leur ``rayon atomique``. Pour ceci, nous allons utiliser
divers tris pour ce faire. En plus nous allons implémenter un tri totalement inutile juste pour démontrer l'importance
d'utiliser le bon algorithme de tri.

# Instructions
- Inscrire les noms et noms d'usager github dans l'entête du module ``tris.py``


# Module fourni
Le module ``utils.py`` vous est fourni et contient une méthode:
- ``charger_donnees(chemin_fichier: str) -> list[dict]``    
  - cette méthode lit un fichier csv contenant les données des éléments du tableau périodique
  - les éléments qui n'ont pas de valeurs pour le rayon atomique ou le rayon ionique
  - Vous devrez regarder le code pour savoir les clés (et leurs types) contenu dans le dictionnaire


# Classes à implémenter

## Element (10 points)
Cette classe représente un élément du tableau périodique.

- Cette classe doit être implémentée dans le module ``element.py``
- La classe doit contenir les propriétés privées suivantes:
  - ``numero_atomique``: int représentant le numéro atomique
  - ``symbole``: str représentant le symbole de l'élément
  - ``rayon_atomique``: float représentant le rayon atomique de l'élément
  - ``rayon_atomique``: float représentant le rayon ionique de l'élément
- Vous devez respecter l'encapsulation.
- Vous devez surcharger au minimum la méthode magique suivante:
  - ``__repr__(self)``
    - elle doit retourner une str sous la forme ``symbole/numero_atomique/rayon_atomique/rayon_ionique`` 
  - vous pourriez avoir besoin d'implémenter d'autres méthodes magiques


## Noeud (20 points)
Cette classe sera nécessaire à l'implémentation d'un arbre binaire de recherche. Vous disposez d'exemples dans le dépôt
du cours pour ceci, vous devez seulement les adapter.

- Cette classe doit être implémentée dans le module ``tris.py``
- La classe doit contenir les propriétés privées suivantes:
  - ``fils_gauche``: représente le fils gauche du noeud (``None`` ou objet de type ``Noeud``)
  - ``fils_droit``: représente le fils droit du noeud (``None`` ou objet de type ``Noeud``)
  - ``element_tableau_periodique``: contient l'élément du tableau périodique (objet de type ``Element``) 
- Vous devez respecter l'encapsulation.

## Tris
Cette classe contient les diverses méthodes statiques pour effectuer les divers tris.
- Cette classe doit être implémentée dans le module ``tris.py``
- Tous les tris à l'exception du ``tri_stupide`` doivent être effectués sur le ``rayon_atomique`` des objets ``Element`` et utiliser une nouvelle copie de la liste d'éléments non-triés.


### Méthodes à implémenter (120 points)
- ``creer_liste_elements(liste_donnees: list[dict]) -> list[Element]``
  - cette méthode crée et retourne une liste contenant les objets de type ``Element``
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``liste_donnees``: une liste de dictionnaires contenant les données pour construire les objets de type ``Element``
- ``tri_a_bulles(tableau: list[Element])``
  - cette méthode doit utiliser le tri à bulles tel que vu dans le cours
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``tableau``: une liste de type ``Element``
- ``tri_a_peigne(tableau: list[Element])``
  - voir la section expliquant les tris
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``tableau``: une liste de type ``Element`` 
- ``tri_cocktail(tableau: list[Element])``
  - voir la section expliquant les tris
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``tableau``: une liste de type ``Element`` 
- ``tri_arborescent(tableau: list[Element]) -> list[Element]``
  - voir la section expliquant les tris
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``tableau``: une liste de type ``Element``
  - elle doit retourner la nouvelle liste contenant les ``Element`` triés
- ``tri_stupide(tableau: list[int]) -> int``
  - voir la section expliquant les tris
  - cette méthode doit être statique
  - elle prend en paramètre:
    - ``tableau``: une liste d'entier
      - Cette liste vous est fournie dans le bloc d'exécution du module (``liste_tri_stupide``)
  - elle retourne le nombre d'itérations requises pour le compléter
  - Pour cette méthode, vous devrez expliquer votre code en détail
    
## Détails sur les tris
### Tri à peigne variante 11
Ce tri est une variation du tri à bulle qui corrige les "défauts" de celui-ci, "les tortues". Les tortues sont les petites
valeurs qui se retrouvent à la fin du tableau qui prendront du temps à migrer vers le début. Au lieu de toujours utiliser un intervalle
de 1 (les valeurs voisines), on compare avec la fin du tableau et on réduit l'intervalle d'un facteur de 1.3 à chaque passe. 

Le pseudo-code pour celui-ci est:
```
        triée := False
        # Au début, on assigne l'intervalle au maximum possible
        intervalle := longueur de la liste
        # Facteur par lequel on réduit l'intervalle à chaque passe
        facteur_de_reduction := 1.3

        Tant que non triée
            # on utilise le plancher de la division
            intervalle := intervalle // facteur_de_reduction 
            # Si l'intervalle est plus petit ou égal à 1, on l'assigne à un (comparaison avec le voisin vers la fin)
            si intervalle <= 1
                intervalle = 1
                triée = True
            # Variante comb-11, si l'intervalle est 9 ou 10, on l'assigne à 11 
            ou si intervalle = 9 or intervalle = 10:
                intervalle = 11

            # On fait comme un tri à bulle mais avec un intervalle de comparaison au lieu que l'intervalle soit toujours 1
            i := 0
            Tant que i + intervalle < longueur de la liste:
                si liste[i] > liste[i+intervalle]
                    échanger(liste[i] et liste[i+intervalle])
                    # On a fait un échange cette passe si, on ne peut garantir que la liste est triée
                    triée = False
                i += 1
```

- [Explication complète](https://fr.wikipedia.org/wiki/Tri_%C3%A0_peigne)

### Tri cocktail
Ce tri corrige en partie le problème des tortues du tri à bulles. Il utilise une deuxième boucle pour que dans chaque passe,
en plus de remonter les éléments vers la droite, il redescend des éléments vers la gauche.
```
fonction tri_cocktail (array liste)
    échangé := vrai
    Répéter tant que échangé
        échangé := faux
        

         Répéter pour tout  i entre 0 et liste.taille - 2
            si liste[i] > liste[i + 1]
                [[Echanger (liste[i], liste[i+1])
                échangé := vrai
            fin si
         fin Répéter
         Répéter pour tout  i (décroissant) entre liste.taille-2 et 0
            si liste[i] > liste[i + 1]
                [[Echanger (liste[i], liste[i+1])
                échangé := vrai
            fin si
         fin Répéter         
     fin tant que
 fin fonction

```

- [Explication complète](https://fr.wikipedia.org/wiki/Tri_cocktail)

### Tri arborescent
Ce tri n'est pas un tri en place. Il utilise une structure de donnée secondaire pour effectuer le tri (un arbre binaire de recherche).
Tel que vu dans le cours, faire une recherche en ordre dans un arbre binaire de recherche, retourne les éléments triés.

Vous devez donc construire un arbre binaire à partir de la liste des objets ``Element`` et ensuite effectuer une recherche en ordre pour retourner une nouvelle liste.

### Tri stupide
Ce tri, tel que son nom l'indique, est seulement utilisé à des fins académiques. Comme il utilise une fonction aléatoire, il est théoriquement non borné pour son pire cas.
Ce pendant, la loi des probabilités fait qu'il devrait éventuellement se terminer.
Il est basé sur le [paradoxe du singe savant](https://fr.wikipedia.org/wiki/Paradoxe_du_singe_savant).

Il consiste à vérifier si la liste est triée. Si elle ne l'est pas, on mélange les éléments au hasard et on recommence.
On l'effectue sur une liste restreinte d'entiers, car si on l'effectue sur la même liste que les autres tris, cela pourrait prendre des heures à compléter.
Vous devrez utiliser ``shuffle()`` du built-in ``random``. Avec les données fournies et la graine (seed) du ``random``, le tri devrait se terminer après 94 itérations. 
```
 fonction tri_stupide (liste)
    tant que la liste n'est pas triée
        mélanger aléatoirement les éléments de la liste
```

[Explication complète](https://fr.wikipedia.org/wiki/Tri_stupide)



# Correction
- Ce travail compte pour 15% de la note finale
- Les barèmes sont entre parenthèses
- Des points seront enlevés pour les erreurs de PEP-008
- Inclure des commentaires explicatifs pour les sections plus complexes.