import numpy as np
import cv2
import math

# ==========================================
# CONFIGURATION DES CHEMINS (ADAPTEZ ICI)
# ==========================================
dossier_base = 'C:\\Users\\manel.boumadane\\Downloads\\161\\'

chemin_image_source = dossier_base + '161.jpg'

chemin_npy_lignes = dossier_base + '161_lines.npy'
chemin_npy_symbols = dossier_base + '161_symbols.npy'
chemin_npy_words = dossier_base + '161_words.npy'

chemin_npy_lignes2 = dossier_base + '161_lines2.npy'
chemin_npy_key_value = dossier_base + '161_KeyValue.npy'
chemin_npy_table = dossier_base + '161_Table.npy'
chemin_npy_linker = dossier_base + '161_linker.npy'

chemin_image_resultat = dossier_base + '161_tout_affiche.jpg'

# ==========================================
# FONCTIONS DE DESSIN GÉOMÉTRIQUE
# ==========================================

def dessiner_ligne_pointillee(img, pt1, pt2, color, thickness=1, gap=15):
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

def superposer_lignes(img, data_lignes):
    print(f"-> Dessin de {len(data_lignes)} lignes...")
    couleur_lignes = (0, 255, 0) # VERT
    for elem in data_lignes:
        try:
            points = elem[1]
            type_ligne = elem[2]
            if not isinstance(points, (list, np.ndarray, tuple)): continue
            if len(points) == 4 and not isinstance(points[0], (list, np.ndarray, tuple)):
                pt1, pt2 = (int(points[1]), int(points[0])), (int(points[3]), int(points[2]))
            elif len(points) == 2:
                pt1, pt2 = (int(points[0][1]), int(points[0][0])), (int(points[1][1]), int(points[1][0]))
            else: continue

            if type_ligne == 'solid':
                cv2.line(img, pt1, pt2, couleur_lignes, 2)
            elif type_ligne == 'dashed':
                dessiner_ligne_pointillee(img, pt1, pt2, couleur_lignes, 2)
        except Exception: pass

def superposer_symboles(img, data_symboles):
    print(f"-> Dessin de {len(data_symboles)} boîtes de symboles...")
    couleur_symboles = (255, 0, 0) # BLEU
    for elem in data_symboles:
        try:
            bbox = elem[1]
            if not isinstance(bbox, (list, np.ndarray, tuple)) or len(bbox) < 4: continue
            cv2.rectangle(img, (int(bbox[1]), int(bbox[0])), (int(bbox[3]), int(bbox[2])), couleur_symboles, 2)
        except Exception: pass

def superposer_texte(img, data_texte):
    print(f"-> Dessin de {len(data_texte)} boîtes de texte et de l'OCR...")
    couleur_texte = (0, 0, 255) # ROUGE
    for elem in data_texte:
        try:
            bbox = elem[1]
            if not isinstance(bbox, (list, np.ndarray, tuple)) or len(bbox) < 4: continue
            x_min, y_min = int(bbox[1]), int(bbox[0])
            cv2.rectangle(img, (x_min, y_min), (int(bbox[3]), int(bbox[2])), couleur_texte, 1)
            if len(elem) > 3:
                cv2.putText(img, str(elem[3]), (x_min, y_min - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, couleur_texte, 1)
        except Exception: pass

# ==========================================
# FONCTIONS DE TEXTE SUR L'IMAGE (DASHBOARD)
# ==========================================

def afficher_dashboard_donnees(img, key_value, table):
    print("-> Ajout des tableaux Key-Value et Table sur l'image...")
    y_offset = 50
    x_offset = 50
    couleur = (0, 0, 0) # NOIR pour le texte du dashboard
    
    # Fond blanc semi-transparent pour lire facilement
    overlay = img.copy()
    cv2.rectangle(overlay, (x_offset-10, y_offset-30), (x_offset + 800, y_offset + 600), (255, 255, 255), -1)
    cv2.addWeighted(overlay, 0.8, img, 0.2, 0, img)

    cv2.putText(img, "--- EXTRACTION KEY-VALUE ---", (x_offset, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.8, couleur, 2)
    y_offset += 30
    try:
        for row in key_value:
            texte = f"{row[0]} : {row[1]}" if len(row) >= 2 else str(row)
            cv2.putText(img, texte[:80], (x_offset, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.6, couleur, 1)
            y_offset += 25
    except Exception as e: print("Erreur KeyValue:", e)

    y_offset += 20
    cv2.putText(img, "--- EXTRACTION TABLEAU ---", (x_offset, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.8, couleur, 2)
    y_offset += 30
    try:
        for row in table:
            texte = " | ".join([str(item).strip() for item in row if str(item).strip()])
            cv2.putText(img, texte[:100], (x_offset, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.6, couleur, 1)
            y_offset += 25
    except Exception as e: print("Erreur Table:", e)

# ==========================================
# EXECUTION PRINCIPALE
# ==========================================

print("=== Début de la superposition ===")
image = cv2.imread(chemin_image_source)

if image is None:
    print(f"Erreur : Impossible de charger l'image source.")
    exit()

image_overlay = image.copy()

try:
    print("Chargement de TOUS les fichiers .npy...")
    lignes = np.load(chemin_npy_lignes, allow_pickle=True)
    symboles = np.load(chemin_npy_symbols, allow_pickle=True)
    words = np.load(chemin_npy_words, allow_pickle=True)
    
    key_value = np.load(chemin_npy_key_value, allow_pickle=True)
    table = np.load(chemin_npy_table, allow_pickle=True)
    
    # On les charge pour s'assurer qu'ils existent, mais on ne les dessine pas
    linker = np.load(chemin_npy_linker, allow_pickle=True)
    lignes2 = np.load(chemin_npy_lignes2, allow_pickle=True)
    print(f"Info: Linker contient {len(linker)} liaisons et Lignes2 contient {len(lignes2)} elements (Données logiques).")

    # 1. Dessiner la géométrie
    superposer_lignes(image_overlay, lignes) 
    superposer_symboles(image_overlay, symboles)
    superposer_texte(image_overlay, words)
    
    # 2. Dessiner les tableaux sous forme de texte sur l'image
    afficher_dashboard_donnees(image_overlay, key_value, table)

    cv2.imwrite(chemin_image_resultat, image_overlay)
    print(f"\nSUCCESS ! Image finale avec TOUT sauvegardée sous : {chemin_image_resultat}")

except Exception as e:
    print(f"\nErreur fatale : {e}")

print("=== Fin de l'exécution ===")