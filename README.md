# 🎨 Color Picker

Un color picker de bureau simple, écrit en Python avec Tkinter. Importez une image, cliquez sur n'importe quel pixel, et récupérez sa couleur au format HEX et RGB.

## Fonctionnalités

- Import d'une image depuis votre ordinateur (PNG, JPG, etc.)
- Sélection de la couleur d'un pixel par simple clic
- Affichage de la couleur piquée sous forme d'un aperçu visuel
- Codes couleur au format **HEX** et **RGB**
- Marqueur visuel indiquant le dernier pixel sélectionné

## Installation

Assurez-vous d'avoir Python 3 installé, puis installez les dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

Lancez l'application :

```bash
python ColorPicker.py
```

Cliquez sur **Select image**, choisissez une image, puis cliquez sur le pixel dont vous voulez connaître la couleur.

## Technologies

- [Python 3](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — interface graphique
- [Pillow](https://python-pillow.org/) — manipulation d'images

## À venir (v2)

- Zoom sur l'image pour une sélection plus précise
- Curseur qui suit la souris en temps réel
- Pipette permettant de piquer n'importe quel pixel de l'écran
- Historique des couleurs piquées
- Copie automatique du code couleur dans le presse-papier

## Auteur

Créé par [Diego2Crocs](https://github.com/Diego2Crocs) dans le cadre de mon apprentissage python.