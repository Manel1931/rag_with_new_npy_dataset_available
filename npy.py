import numpy as np

# Remplacer par le chemin de votre fichier
chemin_fichier = 'C:\\Users\\manel.boumadane\\Downloads\\161\\161_words.npy'

# Charger les données en autorisant les objets Python (allow_pickle=True)
donnees = np.load(chemin_fichier, allow_pickle=True)

# Afficher les données et leurs caractéristiques
print("Forme (Shape) :", donnees.shape)
print("Type de données :", donnees.dtype)
print("\nContenu :\n", donnees)