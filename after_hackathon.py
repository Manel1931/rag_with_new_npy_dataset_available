from pathlib import Path

def generer_arborescence(chemin_dossier: Path, prefixe: str = "") -> str:
    """
    Parcourt récursivement un dossier et retourne son arborescence sous forme de texte.
    """
    arbre = ""
    # Récupérer le contenu du dossier et le trier (dossiers d'abord, puis ordre alphabétique)
    contenu = sorted(chemin_dossier.iterdir(), key=lambda x: (x.is_file(), x.name))
    
    # Préparer les caractères de liaison
    pointeurs = ["├── "] * (len(contenu) - 1) + ["└── "] if contenu else []
    
    for pointeur, chemin in zip(pointeurs, contenu):
        arbre += f"{prefixe}{pointeur}{chemin.name}\n"
        
        # Si c'est un dossier, on explore son contenu (récursivité)
        if chemin.is_dir():
            # Adapter l'espacement pour les sous-niveaux
            extension = "│   " if pointeur == "├── " else "    "
            arbre += generer_arborescence(chemin, prefixe=prefixe + extension)
            
    return arbre

# --- CONFIGURATION ---
# Mettez "." pour le dossier actuel, ou un chemin complet comme "C:/Mon/Dossier"
dossier_cible = "C:\\Users\\manel.boumadane\\Downloads\\DigitizePID_Dataset-20260331T095124Z-1-001" 
fichier_sortie = "arborescence.txt"

# --- EXÉCUTION ---
racine = Path(dossier_cible)

if racine.exists() and racine.is_dir():
    print(f"Génération de l'arborescence pour : {racine.absolute()}")
    
    # On utilise encoding="utf-8" pour supporter les jolis caractères de l'arbre
    with open(fichier_sortie, "w", encoding="utf-8") as f:
        f.write(f"📁 {racine.absolute()}\n")
        f.write(generer_arborescence(racine))
        
    print(f"✅ Terminé ! Le résultat a été sauvegardé dans '{fichier_sortie}'.")
else:
    print("❌ Erreur : Le chemin spécifié n'existe pas ou n'est pas un dossier.")