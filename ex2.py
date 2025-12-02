import json
from typing import List

# --- 1. Classes de Données (Modèle) ---

class Document:
    def __init__(self, titre: str, annee: int):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"DOC: {self.titre} ({self.annee})")

    def to_dict(self):
        """Transforme l'objet en dictionnaire pour le JSON"""
        return {
            "type": "document",
            "titre": self.titre,
            "annee": self.annee
        }

class Livre(Document):
    def __init__(self, titre: str, annee: int, auteur: str):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"LIVRE: {self.titre} par {self.auteur} ({self.annee})")

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "type": "livre",
            "auteur": self.auteur
        })
        return data

class Magazine(Document):
    def __init__(self, titre: str, annee: int, numero: int):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"MAGAZINE: {self.titre} No. {self.numero} ({self.annee})")

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "type": "magazine",
            "numero": self.numero
        })
        return data

# --- 2. Classe de Gestion  ---

class Bibliotheque:
    def __init__(self):
        # Liste qui va contenir des objets (Livre ou Magazine)
        self.documents: List[Document] = []

    def ajouter(self, doc: Document):
        self.documents.append(doc)
        print(f"Ajouté : {doc.titre}")

    def afficher_tout(self):
        print("\n--- Contenu de la Bibliothèque ---")
        if not self.documents:
            print("La bibliothèque est vide.")
        for doc in self.documents:
            doc.afficher()

    def rechercher(self, titre_recherche: str):
        """Recherche insensible à la casse (majuscule/minuscule)"""
        print(f"\n--- Recherche de : '{titre_recherche}' ---")
        trouve = False
        for doc in self.documents:
            # On vérifie si le texte cherché est DANS le titre du document
            if titre_recherche.lower() in doc.titre.lower():
                doc.afficher()
                trouve = True
        
        if not trouve:
            print("Aucun document trouvé.")

    def sauvegarder_json(self, nom_fichier: str):
        """Convertit tous les objets en liste de dicts et sauvegarde"""
        liste_donnees = [doc.to_dict() for doc in self.documents]
        
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(liste_donnees, f, indent=4, ensure_ascii=False)
        print(f"\nSauvegarde effectuée dans '{nom_fichier}'.")

    def charger_json(self, nom_fichier: str):
        """Lit le JSON et recrée les objets Python appropriés"""
        try:
            with open(nom_fichier, 'r', encoding='utf-8') as f:
                liste_donnees = json.load(f)
            
            self.documents = []
            
            for data in liste_donnees:
                if data['type'] == 'livre':
                    nouveau_doc = Livre(data['titre'], data['annee'], data['auteur'])
                elif data['type'] == 'magazine':
                    nouveau_doc = Magazine(data['titre'], data['annee'], data['numero'])
                else:
                    nouveau_doc = Document(data['titre'], data['annee'])
                
                self.documents.append(nouveau_doc)
            
            print(f"\nChargement terminé depuis '{nom_fichier}'.")
            
        except FileNotFoundError:
            print(f"\nErreur : Le fichier '{nom_fichier}' n'existe pas.")

# --- 3. Scénario de Test ---

if __name__ == '__main__':
    # A. Création et remplissage initial
    ma_biblio = Bibliotheque()
    ma_biblio.ajouter(Livre("Le Seigneur des Anneaux", 1954, "Tolkien"))
    ma_biblio.ajouter(Magazine("National Geographic", 2023, 105))
    ma_biblio.ajouter(Livre("Apprendre Python", 2024, "Guido"))

    # B. Test de recherche
    ma_biblio.rechercher("python") 
    ma_biblio.rechercher("harry potter") 

    # C. Sauvegarde sur le disque
    fichier = "biblio_data.json"
    ma_biblio.sauvegarder_json(fichier)

    
    print("\n... Simulation de fermeture du programme ...")
    ma_biblio = Bibliotheque()
    ma_biblio.afficher_tout() 

    # E. Chargement depuis le disque
    ma_biblio.charger_json(fichier)
    ma_biblio.afficher_tout() 