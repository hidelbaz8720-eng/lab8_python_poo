from datetime import datetime
from contextlib import ExitStack


# =====================================================
# PARTIE 1 : Classe ConnectionManager
# =====================================================

class ConnectionManager:

    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")

        if exc_type:
            print(f"Erreur détectée : {exc_type.__name__} — {exc_value}")

        return False


# =====================================================
# PARTIE 1 : Test simple de ConnectionManager
# =====================================================

print("\n========== PARTIE 1 ==========")

with ConnectionManager("Serveur X") as conn:
    print(f"Travail en cours sur {conn.service_name}...")


# =====================================================
# PARTIE 2 : ExitStack + fichier de log + connexion
# =====================================================

print("\n========== PARTIE 2 ==========")

with ExitStack() as stack:

    # Ouverture du fichier log
    log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))

    # Connexion au service
    conn = stack.enter_context(ConnectionManager("Serveur X"))

    # Enregistrement de la tâche dans le fichier
    log.write(
        f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n"
    )

    log.flush()

    print("Tâche enregistrée dans log.txt.")


# =====================================================
# PARTIE 3 : Simulation d'une erreur
# =====================================================

print("\n========== PARTIE 3 ==========")

try:

    with ExitStack() as stack:

        # Ouverture du fichier
        log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))

        # Connexion à la base de données
        conn = stack.enter_context(ConnectionManager("Base Y"))

        # Enregistrement avant l'erreur
        log.write(
            f"[{datetime.now()}] Début du traitement sur {conn.service_name}\n"
        )

        log.flush()

        # Simulation d'une erreur
        raise RuntimeError("Erreur de traitement")

except RuntimeError as e:
    print(f"Exception récupérée : {e}")


# =====================================================
# FIN
# =====================================================

print("\n========== FIN DU TP ==========")
print("Exercice 2 terminé.")