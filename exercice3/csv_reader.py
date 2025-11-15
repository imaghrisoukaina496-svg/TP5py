class CsvException(Exception):
    pass

class FichierIntrouvableException(CsvException):
    pass

class LigneInvalideException(CsvException):
    pass

class PrixNegatifException(CsvException):
    pass

def charger_csv(chemin):
    """
    Lit un CSV d'articles et renvoie une liste de dictionnaires :
    [{"id": ..., "nom": ..., "prix": ...}, ...]

    Exceptions possibles :
    - FichierIntrouvableException
    - LigneInvalideException
    - PrixNegatifException
    """
    pass