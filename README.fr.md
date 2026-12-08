<div align="center">

<img src="src/pdfmanager/resources/logo/pdfmanager.svg" width="88" alt="Logo de PDFManager">

# PDFManager

**Un éditeur PDF gratuit et hors ligne pour Windows.**<br>
Modifiez, commentez, signez, passez à l'OCR, traduisez et allégez vos PDF, sans compte
ni filigrane.

[![Dernière version](https://img.shields.io/github/v/release/alexandreromanini/PDFManager?label=version&color=d93a2b)](https://github.com/alexandreromanini/PDFManager/releases/latest)
[![Compilation](https://github.com/alexandreromanini/PDFManager/actions/workflows/build-windows.yml/badge.svg)](https://github.com/alexandreromanini/PDFManager/actions/workflows/build-windows.yml)
[![Plateforme](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6)](#télécharger)
[![Python](https://img.shields.io/badge/python-3.12-3776AB)](docs/DEVELOPMENT.md)
[![Licence](https://img.shields.io/badge/licence-AGPL--3.0-blue)](LICENSE)

[**Télécharger pour Windows**](https://github.com/alexandreromanini/PDFManager/releases/latest)&emsp;
[Fonctions](#fonctions)&emsp;
[Captures](#captures-décran)&emsp;
[Guide d'utilisation](docs/GUIDE.md)&emsp;
[English](README.md)

<img src="docs/images/screenshot.png" width="900" alt="PDFManager affichant un rapport commenté, avec le panneau d'outils à gauche et les vignettes des pages à droite">

</div>

## Pourquoi PDFManager ?

- Les fonctions courantes d'Acrobat Pro (modification, commentaires, formulaires, signatures,
  OCR, conversions) réunies dans une seule application, gratuite et open source.
- Vos documents sont traités sur votre ordinateur. Rien n'est
  envoyé en ligne, sauf le texte que vous choisissez de traduire avec DeepL.
- Une interface dans le style de Windows 11, avec thèmes clair et sombre, onglets,
  glisser-déposer et raccourcis clavier.
- Tout s'annule, et les fichiers sont enregistrés sans risque de les corrompre. Un fichier
  endommagé est même réparé à l'ouverture.

## Fonctions

| | |
|---|---|
| **Afficher et organiser** | Onglets, vignettes, signets, recherche, affichage continu ou double page, mode présentation. Réordonner, pivoter, supprimer, extraire et insérer des pages ; les recadrer en tirant les bords d'un cadre, comme dans une application photo ; fusionner et scinder des PDF. |
| **Modifier** | Modifier le texte existant sur place (police d'origine gardée si possible), ajouter du texte, des images et des liens, en-têtes, pieds de page, numéros et filigranes. Caviardage qui supprime vraiment le contenu. |
| **Commenter** | Surligner, souligner, barrer, notes, texte libre, formes, dessin à main levée et tampons, chacun à un clic dans sa propre section du panneau d'outils. |
| **Formulaires** | Remplir les formulaires, et créer des champs texte, cases à cocher, listes et champs de signature. |
| **Signer et protéger** | Signature manuscrite, signature numérique (PAdES, avec horodatage) et vérification des signatures ; protection par mot de passe AES-256 et permissions. |
| **Convertir et optimiser** | OCR (français et anglais, intégré), réduction de la taille, PDF vers Word, images ou texte, images et documents Office vers PDF, archivage PDF/A, comparaison de deux PDF. |
| **Traduire** | Traduire tout un document avec DeepL en gardant sa mise en page, car chaque paragraphe et chaque cellule de tableau est réécrit à sa place. 28 langues. |
| **Fichier et affichage** | Enregistrer sous, enregistrer une copie, imprimer, propriétés du document, présentation et rotation de l'affichage, directement dans la barre du document ; thèmes clair et sombre. |
| **Assistant IA** | Résumer un document et lui poser des questions, avec un petit modèle qui fonctionne **hors ligne** sur votre ordinateur (téléchargement facultatif de 2,5 Go). |

Le [guide d'utilisation](docs/GUIDE.md) détaille chaque fonction et ses limites connues.

## Captures d'écran

<table>
  <tr>
    <td><img src="docs/images/dark.png" alt="Thème sombre avec les outils de commentaire"></td>
    <td><img src="docs/images/home.png" alt="Accueil avec les outils populaires et les fichiers récents"></td>
  </tr>
  <tr>
    <td align="center">Thème sombre, avec les outils de commentaire</td>
    <td align="center">Accueil avec les outils populaires et les fichiers récents</td>
  </tr>
</table>

<table>
  <tr>
    <td><img src="docs/images/crop.png" alt="Recadrer une page en tirant les bords d'un cadre"></td>
    <td align="center"><img src="docs/images/translate.png" alt="Fenêtre de traduction"></td>
  </tr>
  <tr>
    <td align="center">Pour recadrer, tirez les bords ou les coins, puis cliquez sur Appliquer</td>
    <td align="center">Traduire un document avec DeepL</td>
  </tr>
</table>

## Télécharger

1. Téléchargez **`PDFManager-x.y.z-setup.exe`** depuis la
   [dernière version](https://github.com/alexandreromanini/PDFManager/releases/latest).
2. Lancez-le. Windows peut afficher *« Windows a protégé votre ordinateur »*, car l'installeur
   n'est pas signé. Cliquez alors sur **Informations complémentaires**, puis **Exécuter quand même**.
3. PDFManager vérifie lui-même les nouvelles versions et se met à jour en un clic.

Il faut Windows 10 ou 11 en 64 bits. Inutile d'installer Python, il est inclus dans
l'installeur. Si besoin, [Ghostscript](https://ghostscript.com/releases/gsdnld.html) sert pour le
PDF/A et [LibreOffice](https://fr.libreoffice.org/download/telecharger-libreoffice/) pour convertir
les documents Office.

### Deux éditions

PDFManager existe en deux éditions, avec les mêmes fonctions et la même apparence.

| | PDFManager (ce dépôt) | [PDFManager-rs](https://github.com/alexandreromanini/PDFManager-rs) |
|---|---|---|
| Écrit en | Python 3.12, PySide6 (Qt), PyMuPDF | Rust, Slint, MuPDF |
| Installeur | ~100 Mo | ~16 Mo |
| Idéal pour | Modifier le code en Python | L'usage quotidien, car il démarre plus vite et pèse moins lourd |

## Vie privée

PDFManager fonctionne hors ligne. Il ne se connecte à Internet que pour

- vérifier les mises à jour sur GitHub ;
- traduire, quand vous utilisez **Traduire le document** (le texte est envoyé à DeepL) ;
- télécharger le modèle d'IA, une seule fois, si vous choisissez d'activer l'assistant.

## Compiler depuis les sources

```bash
python3.12 -m venv .venv
.venv/bin/pip install -e ".[dev,build]"
.venv/bin/python -m pdfmanager            # lancer
.venv/bin/python -m pytest -q             # tests (environ 200, sans affichage)
```

L'installeur Windows est construit par GitHub Actions à chaque version.
[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) explique la compilation et la structure du projet,
avec quelques notes techniques.

## Contribuer

Vous pouvez signaler un bug ou proposer une pull request, en français ou en anglais.
Lisez d'abord [CONTRIBUTING.md](CONTRIBUTING.md). Pour signaler une faille de sécurité, voir
[SECURITY.md](SECURITY.md).

## Licence

PDFManager est un logiciel libre, publié sous la [licence GNU AGPL v3.0 ou ultérieure](LICENSE).

Construit avec [PyMuPDF](https://github.com/pymupdf/PyMuPDF) et [MuPDF](https://mupdf.com),
[Qt for Python](https://doc.qt.io/qtforpython-6/), [pyHanko](https://github.com/MatthiasValvekens/pyHanko),
[pikepdf](https://github.com/pikepdf/pikepdf), [pdf2docx](https://github.com/ArtifexSoftware/pdf2docx),
[Tesseract](https://github.com/tesseract-ocr/tesseract), [llama.cpp](https://github.com/ggml-org/llama.cpp)
et les icônes [Lucide](https://lucide.dev).
