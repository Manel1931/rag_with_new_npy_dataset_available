# import os
# import numpy as np
# import json

# # ==========================================
# # CONFIGURATION DES CHEMINS 
# # ==========================================
# # Le dossier racine de ton dataset
# dossier_dataset = 'C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001\\DigitizePID_Dataset\\'

# # Dossier de sortie pour stocker la base de données textuelle
# dossier_json_rag = os.path.join(dossier_dataset, 'base_donnees_rag')
# os.makedirs(dossier_json_rag, exist_ok=True)

# # ==========================================
# # FONCTION DE CONVERSION POUR UN P&ID
# # ==========================================
# def extraire_graphe_pid(image_id):
#     dossier_npy = os.path.join(dossier_dataset, str(image_id))
    
#     # Si le dossier n'existe pas, on passe au suivant
#     if not os.path.isdir(dossier_npy):
#         return False

#     # Chemins vers tous les fichiers de ce dossier spécifique
#     chemin_mots = os.path.join(dossier_npy, f"{image_id}_words.npy")
#     chemin_symboles = os.path.join(dossier_npy, f"{image_id}_symbols.npy")
#     chemin_linker = os.path.join(dossier_npy, f"{image_id}_linker.npy")
#     chemin_kv = os.path.join(dossier_npy, f"{image_id}_KeyValue.npy")
#     chemin_table = os.path.join(dossier_npy, f"{image_id}_Table.npy")

#     # On initialise le "cerveau" de ce P&ID
#     graphe_pid = {
#         "document_id": str(image_id),
#         "metadonnees_cartouche": [],
#         "tableau_donnees": [],
#         "equipements": []
#     }

#     try:
#         # --- 1. EXTRACTION DES KEY-VALUES (Cartouche du plan) ---
#         if os.path.exists(chemin_kv):
#             kv_data = np.load(chemin_kv, allow_pickle=True)
#             for row in kv_data:
#                 try:
#                     if len(row) >= 2:
#                         graphe_pid["metadonnees_cartouche"].append({
#                             "cle": str(row[0]).strip(), 
#                             "valeur": str(row[1]).strip()
#                         })
#                 except: pass

#         # --- 2. EXTRACTION DU TABLEAU ---
#         if os.path.exists(chemin_table):
#             table_data = np.load(chemin_table, allow_pickle=True)
#             for row in table_data:
#                 try:
#                     # On nettoie et on garde les cellules non vides
#                     ligne_propre = [str(item).strip() for item in row if str(item).strip()]
#                     if ligne_propre:
#                         graphe_pid["tableau_donnees"].append(ligne_propre)
#                 except: pass

#         # --- 3. EXTRACTION DU GRAPHE TOPOLOGIQUE (Mots + Symboles + Linker) ---
#         if os.path.exists(chemin_mots) and os.path.exists(chemin_symboles) and os.path.exists(chemin_linker):
#             mots = np.load(chemin_mots, allow_pickle=True)
#             symboles = np.load(chemin_symboles, allow_pickle=True)
#             linker = np.load(chemin_linker, allow_pickle=True)
            
#             # A. Dictionnaire des mots (ID -> Texte)
#             dict_mots = {}
#             for elem in mots:
#                 try: dict_mots[str(elem[0])] = str(elem[2])
#                 except: pass

#             # B. Dictionnaire des liens (Symbole -> Textes & Lignes)
#             dict_liens = {}
#             for elem in linker:
#                 try:
#                     symbole_id = str(elem[0])
#                     liens_bruts = elem[1] 
                    
#                     mots_lies = []
#                     lignes_liees = []
                    
#                     for lien in liens_bruts:
#                         sous_liens = lien.split(',')
#                         for sl in sous_liens:
#                             sl = sl.strip()
#                             if sl.startswith('word_'):
#                                 vrai_texte = dict_mots.get(sl, "")
#                                 if vrai_texte:
#                                     mots_lies.append(vrai_texte)
#                             elif sl.startswith('line_'):
#                                 lignes_liees.append(sl)
                                
#                     dict_liens[symbole_id] = {
#                         "textes_associes": mots_lies,
#                         "lignes_connectees": lignes_liees
#                     }
#                 except: pass

#             # C. Fusion dans les équipements
#             for elem in symboles:
#                 try:
#                     sym_id = str(elem[0])
#                     bbox = [int(x) for x in elem[1]]
#                     classe_id = str(elem[2])
                    
#                     liens = dict_liens.get(sym_id, {"textes_associes": [], "lignes_connectees": []})
                    
#                     graphe_pid["equipements"].append({
#                         "id": sym_id,
#                         "type_classe": classe_id,
#                         "coordonnees": bbox,
#                         "textes_associes": liens["textes_associes"],
#                         "lignes_connectees": liens["lignes_connectees"]
#                     })
#                 except: pass

#         # 4. SAUVEGARDE DU FICHIER JSON
#         chemin_json = os.path.join(dossier_json_rag, f"PID_{image_id}.json")
#         with open(chemin_json, 'w', encoding='utf-8') as f:
#             json.dump(graphe_pid, f, indent=4, ensure_ascii=False)
            
#         return True

#     except Exception as e:
#         print(f"Erreur inattendue sur l'ID {image_id}: {e}")
#         return False

# # ==========================================
# # EXECUTION PRINCIPALE (BOUCLE)
# # ==========================================
# print("=== DEBUT DE LA CREATION DE LA BASE RAG ===")

# compteur = 0

# # On boucle sur tes dossiers numérotés
# for i in range(500):
#     succes = extraire_graphe_pid(i)
#     if succes:
#         compteur += 1
#         if compteur % 50 == 0:
#             print(f"-> {compteur} P&ID convertis en JSON...")

# print(f"\n=== TERMINE ! {compteur} fichiers JSON créés avec succès. ===")
# print(f"Votre base de données est prête dans : {dossier_json_rag}")


import os
import numpy as np
import json

# ==========================================
# CONFIGURATION DES CHEMINS 
# ==========================================
dossier_dataset = 'C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001\\DigitizePID_Dataset\\'
dossier_json_rag = os.path.join(dossier_dataset, 'base_donnees_rag_2')
os.makedirs(dossier_json_rag, exist_ok=True)

def extraire_graphe_pid(image_id):
    dossier_npy = os.path.join(dossier_dataset, str(image_id))
    if not os.path.isdir(dossier_npy): 
        return False

    chemin_mots = os.path.join(dossier_npy, f"{image_id}_words.npy")
    chemin_symboles = os.path.join(dossier_npy, f"{image_id}_symbols.npy")
    chemin_linker = os.path.join(dossier_npy, f"{image_id}_linker.npy")
    chemin_kv = os.path.join(dossier_npy, f"{image_id}_KeyValue.npy")
    chemin_table = os.path.join(dossier_npy, f"{image_id}_Table.npy")
    chemin_lignes = os.path.join(dossier_npy, f"{image_id}_lines.npy")

    graphe_pid = {
        "document_id": str(image_id),
        "metadonnees_cartouche": [],
        "tableau_donnees": [],
        "equipements": []
    }

    try:
        # 1. Extraction KV et Table
        if os.path.exists(chemin_kv):
            for row in np.load(chemin_kv, allow_pickle=True):
                if len(row) >= 2: 
                    graphe_pid["metadonnees_cartouche"].append({"cle": str(row[0]).strip(), "valeur": str(row[1]).strip()})
        
        if os.path.exists(chemin_table):
            for row in np.load(chemin_table, allow_pickle=True):
                ligne_propre = [str(item).strip() for item in row if str(item).strip()]
                if ligne_propre: 
                    graphe_pid["tableau_donnees"].append(ligne_propre)

        # 2. Dictionnaire des LIGNES
        dict_lignes = {}
        if os.path.exists(chemin_lignes):
            for elem in np.load(chemin_lignes, allow_pickle=True):
                try: dict_lignes[str(elem[0])] = str(elem[2]).strip()
                except: pass

        # 3. Graphe Topologique
        if os.path.exists(chemin_mots) and os.path.exists(chemin_symboles) and os.path.exists(chemin_linker):
            mots = np.load(chemin_mots, allow_pickle=True)
            dict_mots = {str(elem[0]): str(elem[2]) for elem in mots}

            dict_liens = {}
            for elem in np.load(chemin_linker, allow_pickle=True):
                symbole_id = str(elem[0])
                mots_lies, lignes_liees = [], []
                
                for lien in elem[1]:
                    for sl in lien.split(','):
                        sl = sl.strip()
                        if sl.startswith('word_'):
                            texte = dict_mots.get(sl, "")
                            if texte: mots_lies.append(texte)
                        elif sl.startswith('line_'):
                            nom_ligne = dict_lignes.get(sl, "")
                            if nom_ligne: lignes_liees.append(nom_ligne)
                            else: lignes_liees.append("Tuyauterie de connexion (sans label)")
                                
                dict_liens[symbole_id] = {"textes_associes": mots_lies, "lignes_connectees": lignes_liees}

            for elem in np.load(chemin_symboles, allow_pickle=True):
                sym_id = str(elem[0])
                liens = dict_liens.get(sym_id, {"textes_associes": [], "lignes_connectees": []})
                
                graphe_pid["equipements"].append({
                    "nom_interne": sym_id,
                    "type_classe": str(elem[2]),
                    "noms_reels": liens["textes_associes"],
                    "lignes_connectees": liens["lignes_connectees"]
                })

        with open(os.path.join(dossier_json_rag, f"PID_{image_id}.json"), 'w', encoding='utf-8') as f:
            json.dump(graphe_pid, f, indent=4, ensure_ascii=False)
        return True
        
    except Exception as e:
        print(f"Erreur sur le dossier {image_id} : {e}")
        return False

print("=== CREATION DES JSON EN COURS ===")
for i in range(500): 
    extraire_graphe_pid(i)
print("=== TERMINE ! Allez vérifier le dossier base_donnees_rag_2 ===")