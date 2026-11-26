import csv
from datetime import datetime


# =====================================================
# CLASSE BatchProcessor
# =====================================================

class BatchProcessor:

    def __init__(self, csv_path, log_path):
        self.csv_path = csv_path
        self.log_path = log_path
        self.csv_file = None
        self.log_file = None

    # -------------------------------------------------
    # Entrée dans le gestionnaire de contexte
    # -------------------------------------------------

    def __enter__(self):

        try:
            # Ouverture du fichier journal
            self.log_file = open(
                self.log_path,
                "a",
                encoding="utf-8"
            )

            self.log("Début du traitement batch.")

            # Ouverture du fichier CSV
            self.csv_file = open(
                self.csv_path,
                "r",
                encoding="utf-8",
                newline=""
            )

            print("Fichier CSV ouvert.")
            print("Journal ouvert.")

            return self

        except (OSError, csv.Error) as e:

            # Enregistrement de l'erreur si le journal est ouvert
            if self.log_file is not None:
                try:
                    self.log(f"Erreur d'ouverture : {e}")
                except OSError:
                    pass

            # Fermeture des ressources ouvertes
            self.close_resources()

            # Propagation de l'erreur
            raise

    # -------------------------------------------------
    # Méthode de journalisation
    # -------------------------------------------------

    def log(self, message):

        timestamp = datetime.now()

        if self.log_file is None or self.log_file.closed:
            raise OSError("Le fichier journal n'est pas disponible.")

        self.log_file.write(f"[{timestamp}] {message}\n")
        self.log_file.flush()

    # -------------------------------------------------
    # Traitement des opérations
    # -------------------------------------------------

    def process(self):

        reader = csv.DictReader(self.csv_file)

        try:

            for row in reader:

                operation = row.get("operation", "")

                if operation is None or not operation.strip():
                    raise ValueError("Opération vide dans le CSV.")

                operation = operation.strip()

                self.log(f"Début de l'opération : {operation}")

                print(f"Traitement : {operation}")

                # Traitement simulé
                resultat = operation.upper()

                print(f"Résultat : {resultat}")

                self.log(f"Fin de l'opération : {operation}")

        except (OSError, csv.Error, ValueError) as e:

            try:
                self.log(f"Erreur durant le traitement : {e}")
            except OSError:
                pass

            raise

    # -------------------------------------------------
    # Fermeture des ressources
    # -------------------------------------------------

    def close_resources(self):

        # Fermeture du CSV
        if self.csv_file is not None:
            if not self.csv_file.closed:
                try:
                    self.csv_file.close()
                except OSError as e:
                    print(f"Erreur fermeture CSV : {e}")

        # Fermeture du journal
        if self.log_file is not None:
            if not self.log_file.closed:
                try:
                    self.log_file.close()
                except OSError as e:
                    print(f"Erreur fermeture journal : {e}")

    # -------------------------------------------------
    # Sortie du gestionnaire de contexte
    # -------------------------------------------------

    def __exit__(self, exc_type, exc_value, traceback):

        try:

            if exc_type is None:
                self.log("Traitement batch terminé avec succès.")

            else:
                self.log(
                    f"Traitement interrompu : "
                    f"{exc_type.__name__} — {exc_value}"
                )

        except OSError as e:
            print(f"Erreur de journalisation : {e}")

        finally:
            self.close_resources()
            print("Fermeture des ressources terminée.")

        # Ne pas masquer les exceptions
        return False


# =====================================================
# PROGRAMME PRINCIPAL
# =====================================================

print("===== BATCH PROCESSOR =====")

try:

    with BatchProcessor("operations.csv", "journal.log") as batch:

        batch.process()

except (OSError, csv.Error, ValueError) as e:

    print(f"Erreur récupérée : {e}")

print("===== FIN DU PROGRAMME =====")