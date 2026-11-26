from pathlib import Path
from contextlib import contextmanager, ExitStack


# =====================================================
# PARTIE 1 : Gestion manuelle avec __enter__ et __exit__
# =====================================================

class TempFileWriter:

    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w", encoding="utf-8")
        print("Ouverture du fichier temporaire...")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Fermeture du fichier...")
        self.f.close()

        print("Suppression du fichier...")
        self.filepath.unlink(missing_ok=True)

        # Ne pas masquer les exceptions
        return False


print("===== PARTIE 1 =====")

with TempFileWriter() as f:
    f.write("Contenu temporaire\n")
    f.write("Test de gestion de contexte\n")

print("Partie 1 terminée.\n")


# =====================================================
# PARTIE 2 : Utilisation de @contextmanager
# =====================================================

@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w", encoding="utf-8")

    print("Ouverture avec contextmanager...")

    try:
        yield f
    finally:
        print("Fermeture du fichier...")
        f.close()

        print("Suppression du fichier...")
        path.unlink(missing_ok=True)


print("===== PARTIE 2 =====")

with temp_file() as f:
    f.write("Autre test\n")
    f.write("Gestion avec contextmanager\n")

print("Partie 2 terminée.\n")


# =====================================================
# PARTIE 3 : Gestion de plusieurs ressources avec ExitStack
# =====================================================

print("===== PARTIE 3 =====")

paths = ["a.txt", "b.txt", "c.txt"]

with ExitStack() as stack:

    # Ouverture de plusieurs fichiers
    files = [
        stack.enter_context(open(path, "w", encoding="utf-8"))
        for path in paths
    ]

    print("Ouverture des trois fichiers...")

    # Écriture dans chaque fichier
    for f in files:
        f.write("test\n")
        f.write("Gestion avec ExitStack\n")

print("Tous les fichiers sont automatiquement fermés.")

print("Partie 3 terminée.\n")


# =====================================================
# FIN DE L'EXERCICE
# =====================================================

print("Exercice 1 termine avec succes !")