import csv


class Utils:

    @staticmethod
    def charger_donnees(chemin_fichier: str) -> list[dict]:
        liste_dict_elements = []
        with open(chemin_fichier, mode="r", encoding="utf8") as fichier:
            liste_donnees = csv.reader(fichier, delimiter=";")

            for element in liste_donnees:
                if element[2] != "" and element[3] != "":
                    liste_dict_elements.append({"numero_atomique": element[0], "symbole": element[1],
                                                "rayon_atomique": float(element[2]),
                                                "rayon_ionique": float(element[3])})
        return liste_dict_elements

