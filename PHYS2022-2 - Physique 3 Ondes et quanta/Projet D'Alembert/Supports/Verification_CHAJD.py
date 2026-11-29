# -*- coding: utf-8 -*-
"""
=====================================================================================
 Challenge "Jean D'Alembert" - PHYS2022 - 2026-2027
 Programme de VÉRIFICATION de votre fichier de données CHAJDxx.txt
=====================================================================================

 Ce programme vérifie que votre fichier respecte le format demandé, pour qu'il puisse
 être lu automatiquement lors de l'évaluation. Il ne vérifie QUE le format : il ne
 juge ni vos mesures, ni votre résultat.

 Il n'utilise aucune librairie à installer : n'importe quelle installation de
 Python 3 (version 3.6 ou plus récente) suffit.

 UTILISATION
 -----------
   1. Placez ce fichier (Verification_CHAJD.py) dans le MÊME dossier que votre
      fichier CHAJDxx.txt.
   2. Exécutez-le, au choix :
        - Spyder, IDLE, VS Code, PyCharm... : ouvrez ce fichier puis cliquez sur
          "Run" / "Exécuter" (ou touche F5) ;
        - Terminal / invite de commandes, depuis ce dossier :
              python Verification_CHAJD.py
          (ou "python3" ou "py" selon votre installation) ;
        - Jupyter : dans une cellule d'un notebook situé dans ce dossier, tapez
              %run Verification_CHAJD.py
   3. Lisez le message affiché :
        - "FÉLICITATIONS" : votre fichier est conforme ;
        - sinon, la liste des points à corriger, avec les numéros des lignes
          concernées dans votre fichier.

 Si le programme ne trouve pas votre fichier, il vous demandera son nom. Vous
 pouvez aussi l'indiquer directement ci-dessous, entre les guillemets, par exemple :
     FICHIER = "CHAJD07.txt"
"""

FICHIER = ""

# =====================================================================================
#  Il n'est pas nécessaire de lire ni de modifier ce qui suit.
# =====================================================================================

import os
import re
import sys
import glob
import math
import unicodedata

SOURCES = ("REF", "BAL1", "BAL2", "BAL3", "AUTRE", "AUCUNE")
VIDES = ("-", "--", "", "/")
NOMS_COLONNES = ("Série", "n", "Masse", "Delta masse", "Fréquence", "Delta fréquence",
                 "Longueur", "Delta longueur")


class Rapport:
    """Regroupe les messages identiques et la liste des lignes concernées."""

    def __init__(self):
        self.messages = {}

    def C(self, msg, ligne=None):
        self.messages.setdefault(msg, []).append(ligne)

    def lignes_texte(self):
        sortie = []
        for msg, lignes in self.messages.items():
            lignes = sorted(set(k for k in lignes if k is not None))
            if not lignes:
                sortie.append(msg[0].upper() + msg[1:])
            elif len(lignes) == 1:
                sortie.append("Ligne {} : {}".format(lignes[0], msg))
            else:
                sortie.append("Lignes {} : {}".format(", ".join(str(k) for k in lignes), msg))
        return sortie


def sans_accents(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).strip().upper()


def lire_texte(chemin):
    with open(chemin, "rb") as fic:
        brut = fic.read()
    if brut[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return brut.decode("utf-16")
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return brut.decode(enc)
        except UnicodeDecodeError:
            pass
    return None


def nombre(champ, k, nom, rap, vide_permis=False):
    """Convertit un champ en nombre. Signale le problème et retourne None si illisible."""
    c = champ.strip()
    if vide_permis and c in VIDES:
        return float("nan")
    if c == "":
        rap.C("la colonne « {} » est vide.".format(nom), k)
        return None
    if "," in c:
        rap.C("virgule utilisée pour les décimales. Utilisez un POINT (ex. 0.48 et non 0,48).", k)
        c = c.replace(",", ".")
    try:
        v = float(c)
    except ValueError:
        rap.C("« {} » (colonne « {} ») n'est pas un nombre.".format(champ.strip(), nom), k)
        return None
    if math.isnan(v) or math.isinf(v):
        rap.C("valeur « {} » invalide (colonne « {} »).".format(champ.strip(), nom), k)
        return None
    return v


def entier(v, nom, k, rap):
    if v != int(v) or v < 1:
        rap.C("la colonne « {} » doit contenir un nombre entier (1, 2, 3, ...).".format(nom), k)


def lire_resultat(champs, k, rap, resultats):
    if champs[0].strip() != "RESULTAT":
        rap.C("écrivez exactement « RESULTAT » (majuscules, sans accent) en début de ligne.", k)
    if len(champs) != 7:
        rap.C("une ligne RESULTAT doit contenir 7 colonnes séparées par « ; » (RESULTAT ; Série ; "
              "mu_exp ; Delta mu_exp ; Source ; mu_ref ; Delta mu_ref), elle en contient {}."
              .format(len(champs)), k)
        return
    serie = nombre(champs[1], k, "Série", rap)
    mu = nombre(champs[2], k, "mu_exp", rap)
    dmu = nombre(champs[3], k, "Delta mu_exp", rap)
    source = champs[4].strip()
    mur = nombre(champs[5], k, "mu_ref", rap, vide_permis=True)
    dmur = nombre(champs[6], k, "Delta mu_ref", rap, vide_permis=True)
    if None in (serie, mu, dmu, mur, dmur):
        return
    entier(serie, "Série", k, rap)
    if source not in SOURCES:
        rap.C("source « {} » inconnue. Choisissez parmi : {}.".format(source, ", ".join(SOURCES)), k)
    elif source == "AUCUNE":
        if not (math.isnan(mur) and math.isnan(dmur)):
            rap.C("avec la source AUCUNE, écrivez « - » pour mu_ref et pour Delta mu_ref.", k)
    elif math.isnan(mur) or math.isnan(dmur):
        rap.C("avec la source {}, mu_ref et Delta mu_ref doivent être renseignés "
              "(sinon, choisissez la source AUCUNE).".format(source), k)
    resultats.append((k, int(serie)))


def lire_mesure(champs, k, rap, mesures):
    if len(champs) == 1:
        rap.C("aucun « ; » trouvé. Les colonnes doivent être séparées par des points-virgules.", k)
        return
    if len(champs) != 8:
        conseil = (" Avez-vous oublié les colonnes « Série » et « n » au début ?"
                   if len(champs) == 6 else "")
        rap.C("une ligne de mesure doit contenir 8 colonnes séparées par « ; », elle en contient {}.{}"
              .format(len(champs), conseil), k)
        return
    vals = [nombre(c, k, nm, rap) for c, nm in zip(champs, NOMS_COLONNES)]
    if None in vals:
        return
    entier(vals[0], "Série", k, rap)
    entier(vals[1], "n", k, rap)
    mesures.append((k, int(vals[0])))


def analyser(chemin):
    rap = Rapport()
    nom = os.path.basename(chemin)
    mesures, resultats = [], []

    # --- Nom du fichier
    mt = re.match(r"^CHAJD(\d{2})\.txt$", nom)
    if not mt:
        rap.C("nom de fichier « {} » non conforme : il doit être de la forme CHAJDxx.txt, où xx est "
              "votre numéro de groupe en deux chiffres (ex. CHAJD07.txt), en majuscules.".format(nom))
    elif mt.group(1) == "00":
        rap.C("le fichier s'appelle CHAJD00.txt : remplacez 00 par votre numéro de groupe "
              "(ex. CHAJD07.txt pour le groupe 7).")

    texte = lire_texte(chemin)
    if texte is None:
        rap.C("impossible de lire le fichier. Enregistrez-le en texte brut (.txt, encodage UTF-8).")
        return rap, mesures, resultats

    # --- Lecture ligne par ligne
    for k, ligne in enumerate(texte.splitlines(), start=1):
        s = ligne.strip()
        if not s or s.startswith("#"):
            continue
        champs = s.split(";")
        if len(champs) > 1 and champs[-1].strip() == "":   # « ; » final toléré
            champs = champs[:-1]
        if sans_accents(champs[0]).startswith("RESULTAT"):
            lire_resultat(champs, k, rap, resultats)
        else:
            lire_mesure(champs, k, rap, mesures)

    # --- Correspondance entre séries de mesures et lignes RESULTAT
    if not mesures:
        rap.C("aucune ligne de mesure n'a pu être lue.")
        return rap, mesures, resultats
    series = sorted(set(s for _, s in mesures))
    for s in series:
        lignes_res = [k for k, sr in resultats if sr == s]
        if not lignes_res:
            rap.C("série {} : il manque la ligne « RESULTAT ; {} ; ... » correspondante.".format(s, s))
        elif len(lignes_res) > 1:
            rap.C("série {} : il y a {} lignes RESULTAT (lignes {}), une seule est attendue."
                  .format(s, len(lignes_res), ", ".join(str(k) for k in lignes_res)))
    for k, s in resultats:
        if s not in series:
            rap.C("ligne RESULTAT pour la série {}, mais aucune mesure n'appartient à cette série."
                  .format(s), k)

    return rap, mesures, resultats


def trouver_fichier():
    if FICHIER:
        return FICHIER
    if len(sys.argv) > 1 and sys.argv[1].lower().endswith(".txt"):
        return sys.argv[1]
    dossiers = [os.getcwd()]
    try:
        dossiers.insert(0, os.path.dirname(os.path.abspath(__file__)))
    except NameError:   # exécution dans un notebook
        pass
    candidats = []
    for d in dossiers:
        for c in sorted(glob.glob(os.path.join(d, "*.txt"))):
            if os.path.basename(c).upper().startswith("CHAJD") and c not in candidats:
                candidats.append(c)
    if len(candidats) == 1:
        return candidats[0]
    if len(candidats) > 1:
        print("Plusieurs fichiers trouvés :")
        for i, c in enumerate(candidats, start=1):
            print("   {} : {}".format(i, os.path.basename(c)))
        choix = input("Numéro du fichier à vérifier : ").strip()
        try:
            return candidats[int(choix) - 1]
        except (ValueError, IndexError):
            return None
    print("Aucun fichier CHAJDxx.txt trouvé dans le dossier :\n   " + dossiers[0])
    return input("Entrez le nom (ou le chemin complet) de votre fichier : ").strip().strip("\"'")


def main():
    print("=" * 78)
    print(" Vérification du fichier de données - Challenge Jean D'Alembert")
    print("=" * 78)
    chemin = trouver_fichier()
    if not chemin or not os.path.isfile(chemin):
        print("\nFichier introuvable : {}".format(chemin))
        print("Placez ce programme dans le même dossier que votre fichier CHAJDxx.txt.")
        return
    print("Fichier vérifié : {}\n".format(os.path.abspath(chemin)))

    rap, mesures, resultats = analyser(chemin)
    print("Lu : {} ligne(s) de mesure, {} série(s), {} ligne(s) RESULTAT.\n"
          .format(len(mesures), len(set(s for _, s in mesures)), len(resultats)))

    if rap.messages:
        print("À CORRIGER :")
        for msg in rap.lignes_texte():
            print("   - " + msg)
        print("\nATTENTION : votre fichier ne respecte pas le format demandé. "
              "Corrigez les points ci-dessus, puis relancez la vérification.")
    else:
        print("FÉLICITATIONS ! Votre fichier est conforme et pourra être lu lors de l'évaluation.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:   # ne jamais s'arrêter sans explication
        print("\nErreur inattendue : {!r}".format(e))
        print("Vérifiez que votre fichier est bien un fichier texte (.txt) et non un .docx, .xlsx, ...")
    # Fenêtre ouverte par double-clic (Windows) : attendre avant de la fermer
    if sys.stdin is not None and sys.stdin.isatty() and "idlelib" not in sys.modules \
            and "IPython" not in sys.modules and not any("spyder" in m for m in sys.modules):
        try:
            input("\nAppuyez sur Entrée pour fermer.")
        except EOFError:
            pass
