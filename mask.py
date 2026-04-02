# # # # import cv2

# # # # # ==========================================
# # # # # CONFIGURATION DES CHEMINS
# # # # # ==========================================
# # # # dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

# # # # chemin_image_source = dossier_base + '161.jpg'
# # # # chemin_masque = dossier_base + '161_mask.png'
# # # # chemin_resultat = dossier_base + '161_avec_masque.jpg'

# # # # # ==========================================
# # # # # EXECUTION
# # # # # ==========================================
# # # # print("=== Début de la fusion avec le masque ===")

# # # # # 1. Charger l'image originale et le masque
# # # # image = cv2.imread(chemin_image_source)
# # # # masque = cv2.imread(chemin_masque)

# # # # if image is None:
# # # #     print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
# # # #     exit()
# # # # if masque is None:
# # # #     print(f"Erreur : Impossible de charger le masque {chemin_masque}")
# # # #     exit()

# # # # # 2. Vérification de la taille
# # # # # Pour fusionner deux images, elles DOIVENT avoir exactement la même taille.
# # # # # Si le masque est légèrement différent, on le redimensionne de force.
# # # # if image.shape[:2] != masque.shape[:2]:
# # # #     print("-> Redimensionnement du masque pour qu'il corresponde à l'image...")
# # # #     masque = cv2.resize(masque, (image.shape[1], image.shape[0]))

# # # # # 3. Superposer avec transparence (Alpha Blending)
# # # # # cv2.addWeighted combine les deux images. 
# # # # # 0.7 = 70% d'opacité pour l'image originale
# # # # # 0.5 = 50% d'opacité pour le masque
# # # # print("-> Application de la transparence...")
# # # # alpha = 0.7
# # # # beta = 10
# # # # image_fusionnee = cv2.addWeighted(image, alpha, masque, beta, 0)

# # # # # 4. Sauvegarder le résultat
# # # # cv2.imwrite(chemin_resultat, image_fusionnee)
# # # # print(f"\nSUCCESS ! Image fusionnée sauvegardée sous : {chemin_resultat}")

# # # # # Optionnel : Dé-commenter ces lignes pour voir le résultat s'afficher dans une fenêtre
# # # # # cv2.imshow('Image avec Masque', image_fusionnee)
# # # # # cv2.waitKey(0)
# # # # # cv2.destroyAllWindows()

# # # # print("=== Fin de l'exécution ===")


# # # import numpy as np
# # # import cv2

# # # # ==========================================
# # # # CONFIGURATION DES CHEMINS
# # # # ==========================================
# # # dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

# # # # On part de ton image qui a déjà le masque !
# # # chemin_image_source = dossier_base + '161_avec_masque.jpg'
# # # chemin_npy_words = dossier_base + '161_words.npy'

# # # # Le fichier final de sortie
# # # chemin_resultat = dossier_base + '161_final_mots_verts.jpg'

# # # # ==========================================
# # # # EXECUTION PRINCIPALE
# # # # ==========================================
# # # print("=== Début de la superposition des mots ===")

# # # # 1. Charger l'image avec le masque
# # # image = cv2.imread(chemin_image_source)

# # # if image is None:
# # #     print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
# # #     exit()

# # # try:
# # #     # 2. Charger les mots
# # #     print("Chargement du fichier des mots...")
# # #     mots = np.load(chemin_npy_words, allow_pickle=True)
    
# # #     # 3. Paramètres de dessin (VERT)
# # #     # Dans OpenCV, les couleurs sont en BGR (Bleu, Vert, Rouge)
# # #     couleur_verte = (0, 255, 0) 
# # #     epaisseur_box = 2
# # #     police = cv2.FONT_HERSHEY_SIMPLEX
# # #     echelle_police = 0.5
# # #     epaisseur_police = 1

# # #     print(f"-> Dessin de {len(mots)} boîtes de texte en VERT...")

# # #     # 4. Boucle pour dessiner chaque mot
# # # # === PARAMÈTRES D'AJUSTEMENT (Tweak ici si besoin) ===
# # #     # Si les boîtes sont trop à gauche, mets un nombre positif (ex: 15)
# # #     # Si elles sont trop à droite, mets un nombre négatif (ex: -15)
# # #     decalage_x = 0 
# # #     decalage_y = 0 
    
# # #     print(f"-> Dessin de {len(mots)} boîtes de texte en VERT...")

# # #     # 4. Boucle pour dessiner chaque mot
# # #     for elem in mots:
# # #         try:
# # #             bbox = elem[1]
# # #             texte = str(elem[2])

# # #             # 1. Extraction dans le BON ordre (X, Y, X, Y)
# # #             x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])

# # #             # 2. Sécurité : on trouve les vrais minimums et maximums
# # #             x_min = min(x1, x2)
# # #             x_max = max(x1, x2)
# # #             y_min = min(y1, y2)
# # #             y_max = max(y1, y2)

# # #             # 3. Application de ton décalage manuel
# # #             x_min += decalage_x
# # #             x_max += decalage_x
# # #             y_min += decalage_y
# # #             y_max += decalage_y

# # #             # Dessiner le rectangle de la boîte
# # #             cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_verte, epaisseur_box)

# # #             # Dessiner le texte juste au-dessus de la boîte
# # #             cv2.putText(image, texte, (x_min, y_min - 5), police, echelle_police, couleur_verte, epaisseur_police)
            
# # #         except Exception as e:
# # #             pass

# # #     # 5. Sauvegarder le résultat
# # #     cv2.imwrite(chemin_resultat, image)
# # #     print(f"\nSUCCESS ! Image finale sauvegardée sous : {chemin_resultat}")

# # # except Exception as e:
# # #     print(f"\nUne erreur est survenue : {e}")

# # # print("=== Fin de l'exécution ===")

# # import numpy as np
# # import cv2

# # # ==========================================
# # # CONFIGURATION DES CHEMINS
# # # ==========================================
# # dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

# # chemin_image_source = dossier_base + '161_avec_masque.jpg'

# # # Les deux fichiers à superposer
# # chemin_npy_words = dossier_base + '161_words.npy'
# # chemin_npy_lignes2 = dossier_base + '161_lines2.npy'

# # # Fichier de sortie
# # chemin_resultat = dossier_base + '161_mots_verts_et_lignes2_rouges.jpg'

# # # ==========================================
# # # EXECUTION PRINCIPALE
# # # ==========================================
# # print("=== Début de la superposition ===")

# # # 1. Charger l'image avec masque
# # image = cv2.imread(chemin_image_source)

# # if image is None:
# #     print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
# #     exit()

# # try:
# #     print("Chargement des fichiers .npy...")
# #     mots = np.load(chemin_npy_words, allow_pickle=True)
# #     lignes2 = np.load(chemin_npy_lignes2, allow_pickle=True)

# #     # ---------------------------------------------------------
# #     # 2. DESSINER LES MOTS EN VERT
# #     # ---------------------------------------------------------
# #     couleur_verte = (0, 255, 0) 
# #     police = cv2.FONT_HERSHEY_SIMPLEX
    
# #     # Décalages si tu en avais besoin (sinon laisse à 0)
# #     decalage_x = 0 
# #     decalage_y = 0 

# #     print(f"-> Dessin de {len(mots)} mots en VERT...")
# #     for elem in mots:
# #         try:
# #             bbox = elem[1]
# #             texte = str(elem[2])

# #             x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
# #             x_min = min(x1, x2) + decalage_x
# #             x_max = max(x1, x2) + decalage_x
# #             y_min = min(y1, y2) + decalage_y
# #             y_max = max(y1, y2) + decalage_y

# #             cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_verte, 2)
# #             cv2.putText(image, texte, (x_min, y_min - 5), police, 0.5, couleur_verte, 1)
# #         except Exception:
# #             pass

# #     # ---------------------------------------------------------
# #     # 3. DESSINER LES LIGNES2 EN ROUGE
# #     # ---------------------------------------------------------
# #     couleur_rouge = (0, 0, 255) # BGR
# #     epaisseur_ligne = 3 # Un peu plus épais pour bien les voir

# #     print(f"-> Dessin de {len(lignes2)} lignes en ROUGE...")
    
# #     # lignes2 est un tableau 2D, donc on boucle directement sur les sous-listes
# #     for ligne in lignes2:
# #         try:
# #             # ligne contient [x1, y1, x2, y2, flag]
# #             x1, y1, x2, y2 = int(ligne[0]), int(ligne[1]), int(ligne[2]), int(ligne[3])
            
# #             # On applique le même décalage si nécessaire
# #             x1 += decalage_x
# #             x2 += decalage_x
# #             y1 += decalage_y
# #             y2 += decalage_y

# #             pt1 = (x1, y1)
# #             pt2 = (x2, y2)

# #             # Dessiner la ligne
# #             cv2.line(image, pt1, pt2, couleur_rouge, epaisseur_ligne)
# #         except Exception as e:
# #             print(f"Erreur mineure sur une ligne : {e}")

# #     # ---------------------------------------------------------
# #     # 4. SAUVEGARDE
# #     # ---------------------------------------------------------
# #     cv2.imwrite(chemin_resultat, image)
# #     print(f"\nSUCCESS ! Image finale sauvegardée sous : {chemin_resultat}")

# # except Exception as e:
# #     print(f"\nUne erreur est survenue : {e}")

# # print("=== Fin de l'exécution ===")

# import numpy as np
# import cv2
# import math

# # ==========================================
# # CONFIGURATION DES CHEMINS
# # ==========================================
# dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

# chemin_image_source = dossier_base + '161_avec_masque.jpg'

# # Les fichiers de données
# chemin_npy_words = dossier_base + '161_words.npy'
# chemin_npy_lignes = dossier_base + '161_lines.npy'

# # Fichier de sortie
# chemin_resultat = dossier_base + '161_final_mots_lignes.jpg'

# # ==========================================
# # FONCTIONS D'AIDE
# # ==========================================

# def dessiner_ligne_pointillee(img, pt1, pt2, color, thickness=2, gap=15):
#     """Dessine une ligne pointillée (dashed)."""
#     x1, y1 = pt1
#     x2, y2 = pt2
#     distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
#     segments = int(distance / gap) if gap > 0 else 0
    
#     if segments == 0:
#         cv2.line(img, pt1, pt2, color, thickness)
#         return

#     for i in range(segments):
#         start_pt = (int(x1 + (x2 - x1) * i / segments), int(y1 + (y2 - y1) * i / segments))
#         end_pt = (int(x1 + (x2 - x1) * (i + 0.5) / segments), int(y1 + (y2 - y1) * (i + 0.5) / segments))
#         cv2.line(img, start_pt, end_pt, color, thickness)

# # ==========================================
# # EXECUTION PRINCIPALE
# # ==========================================
# print("=== Début de la superposition ===")

# # 1. Charger l'image avec masque
# image = cv2.imread(chemin_image_source)

# if image is None:
#     print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
#     exit()

# try:
#     print("Chargement des fichiers .npy...")
#     mots = np.load(chemin_npy_words, allow_pickle=True)
#     lignes = np.load(chemin_npy_lignes, allow_pickle=True)

#     # Décalages globaux si besoin (pour l'instant à 0)
#     decalage_x = 0 
#     decalage_y = 0 

#     # ---------------------------------------------------------
#     # 2. DESSINER LES LIGNES EN ORANGE
#     # ---------------------------------------------------------
#     # BGR (Bleu, Vert, Rouge) : l'Orange c'est Rouge(255) + Vert(165)
#     couleur_orange = (0, 165, 255) 
#     epaisseur_ligne = 3 

#     print(f"-> Dessin de {len(lignes)} lignes en ORANGE...")
    
#     for elem in lignes:
#         try:
#             coords = elem[1]
#             type_ligne = str(elem[3]).strip().lower()

#             x1, y1, x2, y2 = int(coords[0]), int(coords[1]), int(coords[2]), int(coords[3])

#             x1 += decalage_x
#             x2 += decalage_x
#             y1 += decalage_y
#             y2 += decalage_y

#             pt1 = (x1, y1)
#             pt2 = (x2, y2)

#             if type_ligne == 'solid':
#                 cv2.line(image, pt1, pt2, couleur_orange, epaisseur_ligne)
#             elif type_ligne == 'dashed':
#                 dessiner_ligne_pointillee(image, pt1, pt2, couleur_orange, epaisseur_ligne)
#             else:
#                 # S'il n'y a pas de style précisé, on dessine en continu par défaut
#                 cv2.line(image, pt1, pt2, couleur_orange, epaisseur_ligne)
                
#         except Exception as e:
#             pass # Ignore les lignes mal formées

#     # ---------------------------------------------------------
#     # 3. DESSINER LES MOTS EN VERT
#     # ---------------------------------------------------------
#     couleur_verte = (0, 255, 0) 
#     police = cv2.FONT_HERSHEY_SIMPLEX

#     print(f"-> Dessin de {len(mots)} mots en VERT...")
#     for elem in mots:
#         try:
#             bbox = elem[1]
#             texte = str(elem[2])

#             x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
#             x_min = min(x1, x2) + decalage_x
#             x_max = max(x1, x2) + decalage_x
#             y_min = min(y1, y2) + decalage_y
#             y_max = max(y1, y2) + decalage_y

#             cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_verte, 2)
#             cv2.putText(image, texte, (x_min, y_min - 5), police, 0.5, couleur_verte, 1)
#         except Exception:
#             pass

#     # ---------------------------------------------------------
#     # 4. SAUVEGARDE
#     # ---------------------------------------------------------
#     cv2.imwrite(chemin_resultat, image)
#     print(f"\nSUCCESS ! Image finale sauvegardée sous : {chemin_resultat}")

# except Exception as e:
#     print(f"\nUne erreur est survenue : {e}")

# print("=== Fin de l'exécution ===")


import numpy as np
import cv2
import math

# ==========================================
# CONFIGURATION DES CHEMINS
# ==========================================
dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

chemin_image_source = dossier_base + '161_avec_masque.jpg'

# Les fichiers de données
chemin_npy_words = dossier_base + '161_words.npy'
chemin_npy_lignes = dossier_base + '161_lines.npy'
chemin_npy_symboles = dossier_base + '161_symbols.npy'

# Fichier de sortie
chemin_resultat = dossier_base + '161_final_complet.jpg'

# ==========================================
# FONCTIONS D'AIDE
# ==========================================

def dessiner_ligne_pointillee(img, pt1, pt2, color, thickness=2, gap=15):
    """Dessine une ligne pointillée (dashed)."""
    x1, y1 = pt1
    x2, y2 = pt2
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    segments = int(distance / gap) if gap > 0 else 0
    
    if segments == 0:
        cv2.line(img, pt1, pt2, color, thickness)
        return

    for i in range(segments):
        start_pt = (int(x1 + (x2 - x1) * i / segments), int(y1 + (y2 - y1) * i / segments))
        end_pt = (int(x1 + (x2 - x1) * (i + 0.5) / segments), int(y1 + (y2 - y1) * (i + 0.5) / segments))
        cv2.line(img, start_pt, end_pt, color, thickness)

# ==========================================
# EXECUTION PRINCIPALE
# ==========================================
print("=== Début de la superposition ===")

# 1. Charger l'image avec masque
image = cv2.imread(chemin_image_source)

if image is None:
    print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
    exit()

try:
    print("Chargement des fichiers .npy...")
    mots = np.load(chemin_npy_words, allow_pickle=True)
    lignes = np.load(chemin_npy_lignes, allow_pickle=True)
    symboles = np.load(chemin_npy_symboles, allow_pickle=True)

    # Décalages globaux si besoin (pour l'instant à 0)
    decalage_x = 0 
    decalage_y = 0 
    police = cv2.FONT_HERSHEY_SIMPLEX

    # ---------------------------------------------------------
    # 2. DESSINER LES LIGNES EN ORANGE
    # ---------------------------------------------------------
    couleur_orange = (0, 165, 255) # BGR
    epaisseur_ligne = 3 

    print(f"-> Dessin de {len(lignes)} lignes en ORANGE...")
    for elem in lignes:
        try:
            coords = elem[1]
            type_ligne = str(elem[3]).strip().lower()

            x1, y1, x2, y2 = int(coords[0]), int(coords[1]), int(coords[2]), int(coords[3])

            x1 += decalage_x; x2 += decalage_x
            y1 += decalage_y; y2 += decalage_y

            if type_ligne == 'solid':
                cv2.line(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
            elif type_ligne == 'dashed':
                dessiner_ligne_pointillee(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
            else:
                cv2.line(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
        except Exception: pass

    # ---------------------------------------------------------
    # 3. DESSINER LES SYMBOLES EN BLEU
    # ---------------------------------------------------------
    couleur_bleue = (255, 0, 0) # BGR
    print(f"-> Dessin de {len(symboles)} symboles en BLEU...")
    
    for elem in symboles:
        try:
            bbox = elem[1]
            label_symbole = str(elem[2]) # Le numéro de la classe/symbole

            x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
            x_min = min(x1, x2) + decalage_x
            x_max = max(x1, x2) + decalage_x
            y_min = min(y1, y2) + decalage_y
            y_max = max(y1, y2) + decalage_y

            # Dessiner la boîte du symbole
            cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_bleue, 2)
            # Écrire l'ID du symbole juste au-dessus
            cv2.putText(image, f"Sym:{label_symbole}", (x_min, y_min - 5), police, 0.5, couleur_bleue, 1)
        except Exception: pass

    # ---------------------------------------------------------
    # 4. DESSINER LES MOTS EN VERT
    # ---------------------------------------------------------
    couleur_verte = (0, 255, 0) # BGR
    print(f"-> Dessin de {len(mots)} mots en VERT...")
    
    for elem in mots:
        try:
            bbox = elem[1]
            texte = str(elem[2])

            x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
            x_min = min(x1, x2) + decalage_x
            x_max = max(x1, x2) + decalage_x
            y_min = min(y1, y2) + decalage_y
            y_max = max(y1, y2) + decalage_y

            cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_verte, 2)
            cv2.putText(image, texte, (x_min, y_min - 5), police, 0.5, couleur_verte, 1)
        except Exception: pass

    # ---------------------------------------------------------
    # 5. SAUVEGARDE
    # ---------------------------------------------------------
    cv2.imwrite(chemin_resultat, image)
    print(f"\nSUCCESS ! Image finale sauvegardée sous : {chemin_resultat}")

except Exception as e:
    print(f"\nUne erreur est survenue : {e}")

print("=== Fin de l'exécution ===")

#__________________________________________________________________________________


# ajouter le jaune 
# import numpy as np
# import cv2
# import math

# # ==========================================
# # CONFIGURATION DES CHEMINS
# # ==========================================
# dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

# chemin_image_source = dossier_base + '161_avec_masque.jpg'

# # Les fichiers de données
# chemin_npy_words = dossier_base + '161_words.npy'
# chemin_npy_lignes = dossier_base + '161_lines.npy'
# chemin_npy_symboles = dossier_base + '161_symbols.npy'

# # Fichier de sortie
# chemin_resultat = dossier_base + '161_final_complet.jpg'

# # ==========================================
# # FONCTIONS D'AIDE
# # ==========================================

# def dessiner_ligne_pointillee(img, pt1, pt2, color, thickness=2, gap=15):
#     """Dessine une ligne pointillée (dashed)."""
#     x1, y1 = pt1
#     x2, y2 = pt2
#     distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
#     segments = int(distance / gap) if gap > 0 else 0
    
#     if segments == 0:
#         cv2.line(img, pt1, pt2, color, thickness)
#         return

#     for i in range(segments):
#         start_pt = (int(x1 + (x2 - x1) * i / segments), int(y1 + (y2 - y1) * i / segments))
#         end_pt = (int(x1 + (x2 - x1) * (i + 0.5) / segments), int(y1 + (y2 - y1) * (i + 0.5) / segments))
#         cv2.line(img, start_pt, end_pt, color, thickness)

# # ==========================================
# # EXECUTION PRINCIPALE
# # ==========================================
# print("=== Début de la superposition ===")

# # 1. Charger l'image avec masque
# image = cv2.imread(chemin_image_source)

# if image is None:
#     print(f"Erreur : Impossible de charger l'image {chemin_image_source}")
#     exit()

# try:
#     print("Chargement des fichiers .npy...")
#     mots = np.load(chemin_npy_words, allow_pickle=True)
#     lignes = np.load(chemin_npy_lignes, allow_pickle=True)
#     symboles = np.load(chemin_npy_symboles, allow_pickle=True)

#     # Décalages globaux si besoin (pour l'instant à 0)
#     decalage_x = 0 
#     decalage_y = 0 
#     police = cv2.FONT_HERSHEY_SIMPLEX

#     # ---------------------------------------------------------
#     # 2. DESSINER LES LIGNES EN ORANGE
#     # ---------------------------------------------------------
#     couleur_orange = (0, 165, 255) # BGR
#     epaisseur_ligne = 3 

#     print(f"-> Dessin de {len(lignes)} lignes en ORANGE...")
#     for elem in lignes:
#         try:
#             coords = elem[1]
#             type_ligne = str(elem[3]).strip().lower()

#             x1, y1, x2, y2 = int(coords[0]), int(coords[1]), int(coords[2]), int(coords[3])

#             x1 += decalage_x; x2 += decalage_x
#             y1 += decalage_y; y2 += decalage_y

#             if type_ligne == 'solid':
#                 cv2.line(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
#             elif type_ligne == 'dashed':
#                 dessiner_ligne_pointillee(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
#             else:
#                 cv2.line(image, (x1, y1), (x2, y2), couleur_orange, epaisseur_ligne)
#         except Exception: pass

#     # ---------------------------------------------------------
#     # 3. DESSINER LES SYMBOLES EN BLEU
#     # ---------------------------------------------------------
#     couleur_bleue = (255, 0, 0) # BGR
#     print(f"-> Dessin de {len(symboles)} symboles en BLEU...")
    
#     for elem in symboles:
#         try:
#             bbox = elem[1]
#             label_symbole = str(elem[2]) # Le numéro de la classe/symbole

#             x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
#             x_min = min(x1, x2) + decalage_x
#             x_max = max(x1, x2) + decalage_x
#             y_min = min(y1, y2) + decalage_y
#             y_max = max(y1, y2) + decalage_y

#             # Dessiner la boîte du symbole
#             cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_bleue, 2)
#             # Écrire l'ID du symbole juste au-dessus
#             cv2.putText(image, f"Sym:{label_symbole}", (x_min, y_min - 5), police, 0.5, couleur_bleue, 1)
#         except Exception: pass

#     # ---------------------------------------------------------
#     # 4. DESSINER LES MOTS EN JAUNE
#     # ---------------------------------------------------------
#     couleur_jaune = (0, 255, 255) # BGR: Bleu=0, Vert=255, Rouge=255
#     print(f"-> Dessin de {len(mots)} mots en JAUNE...")
    
#     for elem in mots:
#         try:
#             bbox = elem[1]
#             texte = str(elem[2])

#             x1, y1, x2, y2 = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
            
#             x_min = min(x1, x2) + decalage_x
#             x_max = max(x1, x2) + decalage_x
#             y_min = min(y1, y2) + decalage_y
#             y_max = max(y1, y2) + decalage_y

#             # Dessiner la boîte du mot en jaune
#             cv2.rectangle(image, (x_min, y_min), (x_max, y_max), couleur_jaune, 2)
#             # Écrire le texte OCR détecté en jaune
#             cv2.putText(image, texte, (x_min, y_min - 5), police, 0.5, couleur_jaune, 1)
#         except Exception: pass

#     # ---------------------------------------------------------
#     # 5. SAUVEGARDE
#     # ---------------------------------------------------------
#     cv2.imwrite(chemin_resultat, image)
#     print(f"\nSUCCESS ! Image finale sauvegardée sous : {chemin_resultat}")

# except Exception as e:
#     print(f"\nUne erreur est survenue : {e}")

# print("=== Fin de l'exécution ===")