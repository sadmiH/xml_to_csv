import xml.etree.ElementTree as ET
import csv

def xml_vers_csv(fichier_xml, fichier_csv):
    arbre = ET.parse(fichier_xml)
    racine = arbre.getroot()

    with open(fichier_csv, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        # Écriture des en-têtes
        writer.writerow(['ID', 'Nom', 'Email'])

        # Parcours des balises <utilisateur>
        for user in racine.findall('utilisateur'):
            user_id = user.get('id')
            nom = user.find('nom').text
            email = user.find('email').text
            writer.writerow([user_id, nom, email])

if __name__ == "__main__":
    xml_vers_csv('donnees.xml', 'resultat.csv')
    print("Conversion terminée !")
