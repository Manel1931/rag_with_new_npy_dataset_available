import os
import glob
import numpy as np
import cv2
import math

# ==========================================
# CONFIGURATION DES CHEMINS 
# ==========================================
dossier_dataset = 'C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001\\DigitizePID_Dataset\\'

# Chemins vers les sous-dossiers spécifiques
dossier_images = os.path.join(dossier_dataset, 'image_2', 'image_2')
dossier_masques = os.path.join(dossier_dataset, 'mask', 'mask')

# Dossier de sortie pour les images annotées
dossier_resultats = os.path.join(dossier_dataset, 'resultats_visuels')
os.makedirs(dossier_resultats, exist_ok=True)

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
# FONCTION DE TRAITEMENT POUR UNE IMAGE
# ==========================================
def traiter_image(image_id):
    # 1. Construction des chemins spécifiques à cet ID
    chemin_img = os.path.join(dossier_images, f"{image_id}.jpg")
    chemin_mask = os.path.join(dossier_masques, f"{image_id}_mask.png")
    
    dossier_npy = os.path.join(dossier_dataset, str(image_id))
    chemin_lignes = os.path.join(dossier_npy, f"{image_id}_lines.npy")
    chemin_symboles = os.path.join(dossier_npy, f"{image_id}_symbols.npy")
    chemin_mots = os.path.join(dossier_npy, f"{image_id}_words.npy")
    
    chemin_sortie = os.path.join(dossier_resultats, f"{image_id}_final.jpg")

    # 2. Chargement de l'image et du masque
    image = cv2.imread(chemin_img)
    if image is None:
        print(f"Erreur: Image {image_id}.jpg introuvable à {chemin_img}")
        return
        
    masque = cv2.imread(chemin_mask)
    if masque is not None:
        if image.shape[:2] != masque.shape[:2]:
            masque = cv2.resize(masque, (image.shape[1], image.shape[0]))
        # Fusion avec transparence
        image = cv2.addWeighted(image, 0.7, masque, 0.5, 0)
    else:
        # Si pas de masque, on utilise l'image brute, pas grave !
        pass 

    # 3. Chargement des NPY 
    decalage_x = 0 
    decalage_y = 0 
    police = cv2.FONT_HERSHEY_SIMPLEX

    # ---------------------------------------------------------
    # DESSINER LES LIGNES EN ORANGE
    # ---------------------------------------------------------
    if os.path.exists(chemin_lignes):
        lignes = np.load(chemin_lignes, allow_pickle=True)
        couleur_orange = (0, 165, 255) # BGR
        epaisseur_ligne = 3 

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
    # DESSINER LES SYMBOLES EN BLEU
    # ---------------------------------------------------------
    if os.path.exists(chemin_symboles):
        symboles = np.load(chemin_symboles, allow_pickle=True)
        couleur_bleue = (255, 0, 0) # BGR
        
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
    # DESSINER LES MOTS EN VERT
    # ---------------------------------------------------------
    if os.path.exists(chemin_mots):
        mots = np.load(chemin_mots, allow_pickle=True)
        couleur_verte = (0, 255, 0) # BGR
        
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

    # 4. Sauvegarde de l'image finale
    cv2.imwrite(chemin_sortie, image)
    print(f"-> Succès : {image_id}_final.jpg")

# ==========================================
# EXECUTION PRINCIPALE (BOUCLE)
# ==========================================
print("=== DEBUT DU TRAITEMENT PAR LOT ===")

liste_images = glob.glob(os.path.join(dossier_images, "*.jpg"))
print(f"Nombre total d'images trouvées : {len(liste_images)}")

for chemin_complet in liste_images:
    # Extraire l'ID (ex: "161" depuis "161.jpg")
    nom_fichier = os.path.basename(chemin_complet)
    image_id = nom_fichier.replace('.jpg', '')
    traiter_image(image_id)

print("\n=== TRAITEMENT TERMINE ! ===")
print(f"Toutes vos images annotées sont dans : {dossier_resultats}")