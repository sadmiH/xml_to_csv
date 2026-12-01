import os
from xml__csv import xml_vers_csv

def test_conversion():
    xml_vers_csv('donnees.xml', 'test_sortie.csv')
    
    # Vérifie que le fichier a bien été créé
    assert os.path.exists('test_sortie.csv')
    
    # Vérifie le contenu
    with open('test_sortie.csv', encoding='utf-8') as f:
        lignes = f.readlines()
        assert len(lignes) == 3  # 1 en-tête + 2 utilisateurs
        assert "Dupont" in lignes[1]
        
    os.remove('test_sortie.csv') # Nettoyage
    print("Test réussi avec succès !")

if __name__ == "__main__":
    test_conversion()
