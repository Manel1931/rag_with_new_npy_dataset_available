# import re
# from google import genai
# from google.genai import types
# import os
# import json
# import chromadb
# from chromadb.utils import embedding_functions
# from google import genai

# # ==========================================
# # 1. CONFIGURATION GEMINI (VERTEX AI)
# # ==========================================
# client = genai.Client(
#     vertexai=True,
#     project="g-20251029-319565614788",
#     location="europe-west9"
# )

# # ==========================================
# # 2. CONFIGURATION CHROMADB (BASE VECTORIELLE)
# # ==========================================
# dossier_json_rag = 'C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001\\DigitizePID_Dataset\\base_donnees_rag'

# # On crée une base de données locale dans le dossier courant
# chroma_client = chromadb.PersistentClient(path="./chroma_db_pid")

# # On utilise un petit modèle local gratuit pour transformer le texte en vecteurs
# # La première exécution va le télécharger automatiquement (environ 80 Mo)
# modele_embedding = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

# # On crée (ou on récupère) notre "collection" de P&ID
# collection = chroma_client.get_or_create_collection(
#     name="pid_collection",
#     embedding_function=modele_embedding
# )

# # ==========================================
# # 3. ÉTAPE D'INGESTION (À lancer une fois)
# # ==========================================
# def peupler_base_vectorielle():
#     print("-> Vérification de la base de données...")
    
#     # Si la base contient déjà des documents, on évite de tout recalculer
#     if collection.count() > 0:
#         print(f"La base contient déjà {collection.count()} documents. Ingestion ignorée.")
#         return

#     print("-> Ingestion des fichiers JSON dans ChromaDB (cela peut prendre une minute)...")
    
#     documents = []
#     metadatas = []
#     ids = []

#     # On lit tous les fichiers JSON du dossier
#     for fichier in os.listdir(dossier_json_rag):
#         if fichier.endswith('.json'):
#             chemin_complet = os.path.join(dossier_json_rag, fichier)
            
#             with open(chemin_complet, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
                
#                 # L'ID du document pour ChromaDB
#                 doc_id = f"PID_{data.get('document_id', 'inconnu')}"
                
#                 # On convertit tout le JSON en texte brut pour que la recherche vectorielle puisse le lire
#                 contenu_texte = json.dumps(data, ensure_ascii=False)
                
#                 documents.append(contenu_texte)
#                 metadatas.append({"source": doc_id})
#                 ids.append(doc_id)

#     # On envoie tout à ChromaDB par lots
#     if documents:
#         collection.add(
#             documents=documents,
#             metadatas=metadatas,
#             ids=ids
#         )
#         print(f"-> Succès : {len(documents)} P&ID ont été vectorisés et sauvegardés !")
#     else:
#         print("-> Aucun fichier JSON trouvé dans le dossier.")

# # ==========================================
# # 4. ÉTAPE DE GÉNÉRATION (Le RAG en action)
# # ==========================================
# def poser_question_pid(question):
#     print(f"\n[Recherche en cours...] Question : {question}")
    
#     # --- LA CORRECTION EST ICI ---
#     # On cherche si l'utilisateur mentionne un numéro de document précis
#     match = re.search(r'(?:document|plan|pid|p&id)\s*(\d+)', question, re.IGNORECASE)
    
#     filtre_metadata = None
#     if match:
#         numero_doc = match.group(1)
#         filtre_metadata = {"source": f"PID_{numero_doc}"}
#         print(f"[Filtre activé : Recherche ciblée sur le document PID_{numero_doc}]")
    
#     # 1. Recherche (Retrieval) dans ChromaDB
#     # On ajoute le paramètre 'where' pour forcer la base à chercher au bon endroit
#     resultats = collection.query(
#         query_texts=[question],
#         n_results=3 if not filtre_metadata else 1, # Si on filtre, on a besoin que d'un seul document
#         where=filtre_metadata
#     )
    
#     if not resultats['documents'] or not resultats['documents'][0]:
#         print("Aucun document trouvé pour cette question.")
#         return

#     documents_trouves = resultats['documents'][0]
#     sources_trouvees = [meta['source'] for meta in resultats['metadatas'][0]]
    
#     print(f"[Analyse des sources : {', '.join(sources_trouvees)}]")
    
#     # On assemble les documents trouvés en un seul grand bloc de texte (le Contexte)
#     contexte_global = "\n\n--- DOCUMENT SUIVANT ---\n\n".join(documents_trouves)
    
#     # 2. Construction du Prompt (Génération)
#     prompt_rag = f"""
#     Tu es un assistant ingénieur expert en lecture et analyse de schémas P&ID (Piping and Instrumentation Diagram).
#     Utilise UNIQUEMENT le contexte JSON fourni ci-dessous pour répondre à la question de l'utilisateur. 
#     Si la réponse ne se trouve pas dans le contexte, dis simplement que tu ne sais pas.
#     Sois précis et cite le nom ou l'ID de l'équipement concerné quand tu réponds.

#     CONTEXTE EXTRAIT DES SCHÉMAS (Format JSON) :
#     {contexte_global}

#     QUESTION DE L'UTILISATEUR :
#     {question}
#     """

#     # 3. Appel à Gemini via Vertex AI
#     print("[Interrogation de Gemini...]")
#     reponse = client.models.generate_content(
#         model="gemini-2.0-flash",
#         contents=prompt_rag
#     )
   
#     print("\n================ RÉPONSE DE GEMINI ================")
#     print(reponse.text)
#     print("===================================================\n")


#     # ==========================================
# # EXECUTION PRINCIPALE
# # ==========================================
# if __name__ == "__main__":
#     # 1. On remplit la base (si ce n'est pas déjà fait)
#     peupler_base_vectorielle()
    
#     # 2. On pose des questions !
#     question_test = "Dans le document 161, quels sont les textes et lignes connectés à l'équipement STA ?"
#     poser_question_pid(question_test)


import re
import os
import json
import chromadb
from chromadb.utils import embedding_functions
from google import genai

# ==========================================
# CONFIGURATION
# ==========================================
client = genai.Client(
    vertexai=True,
    project="g-20251029-319565614788",
    location="europe-west9"
)

# ATTENTION : On pointe vers le bon dossier de JSON
dossier_json_rag = 'C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001\\DigitizePID_Dataset\\base_donnees_rag_2'

chroma_client = chromadb.PersistentClient(path="./chroma_db_pid")
modele_embedding = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = chroma_client.get_or_create_collection(name="pid_collection", embedding_function=modele_embedding)

# ==========================================
# INGESTION
# ==========================================
def peupler_base_vectorielle():
    if collection.count() > 0:
        print(f"La base contient déjà {collection.count()} documents. Ingestion ignorée.")
        return

    print("-> Ingestion des fichiers JSON dans ChromaDB...")
    documents, metadatas, ids = [], [], []

    for fichier in os.listdir(dossier_json_rag):
        if fichier.endswith('.json'):
            with open(os.path.join(dossier_json_rag, fichier), 'r', encoding='utf-8') as f:
                data = json.load(f)
                doc_id = f"PID_{data.get('document_id', 'inconnu')}"
                documents.append(json.dumps(data, ensure_ascii=False))
                metadatas.append({"source": doc_id})
                ids.append(doc_id)

    if documents:
        collection.add(documents=documents, metadatas=metadatas, ids=ids)
        print(f"-> Succès : {len(documents)} P&ID vectorisés !")
    else:
        print("-> Aucun fichier JSON trouvé.")

# ==========================================
# RAG ET GEMINI
# ==========================================
def poser_question_pid(question):
    print(f"\n[Recherche en cours...] Question : {question}")
    
    match = re.search(r'(?:document|plan|pid|p&id)\s*(\d+)', question, re.IGNORECASE)
    filtre_metadata = {"source": f"PID_{match.group(1)}"} if match else None
    
    if filtre_metadata: print(f"[Filtre activé : {filtre_metadata}]")
    
    resultats = collection.query(
        query_texts=[question],
        n_results=3 if not filtre_metadata else 1,
        where=filtre_metadata
    )
    
    if not resultats['documents'] or not resultats['documents'][0]:
        print("Aucun document trouvé pour cette question.")
        return

    documents_trouves = resultats['documents'][0]
    contexte_global = "\n\n--- DOCUMENT SUIVANT ---\n\n".join(documents_trouves)
    
    prompt_rag = f"""
    Tu es un assistant ingénieur expert en lecture et analyse de schémas P&ID.
    Utilise UNIQUEMENT le contexte JSON fourni ci-dessous pour répondre. 

    RÈGLES TRÈS IMPORTANTES :
    1. Ne mentionne JAMAIS les identifiants informatiques comme "symbol_11" ou "nom_interne".
    2. Utilise TOUJOURS les "noms_reels" (textes associés) pour désigner un équipement.
    3. Pour les lignes, utilise la valeur exacte fournie dans la liste "lignes_connectees".

    CONTEXTE EXTRAIT DES SCHÉMAS (Format JSON) :
    {contexte_global}

    QUESTION DE L'UTILISATEUR :
    {question}
    """

    print("[Interrogation de Gemini...]")
    reponse = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt_rag
    )
   
    print("\n================ RÉPONSE DE GEMINI ================")
    print(reponse.text)
    print("===================================================\n")

if __name__ == "__main__":
    peupler_base_vectorielle()
    poser_question_pid("Dans le document 161, quels sont les textes et lignes connectés à l'équipement GRO326 ?")