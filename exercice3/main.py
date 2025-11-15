from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    chemin = "articles.csv"
    try:
        articles = charger_csv(chemin)
        print("CSV charge avec succes !")
        for art in articles:
            print(art)
    except FichierIntrouvableException:
        print(f"Erreur : le fichier '{chemin}' est introuvable.")
    except LigneInvalideException as e:
        print(f"Erreur dans une ligne du CSV : {e}")
    except PrixNegatifException as e:
        print(f"Prix invalide détecté : {e}")
    except Exception as e:
        print(f"Erreur inattendue : {e}")

if __name__ == "__main__":
    main()
