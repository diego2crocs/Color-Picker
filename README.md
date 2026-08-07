# 🎨 Color Picker
 
Un color picker de bureau écrit en Python avec Tkinter. Piquez une couleur depuis une image importée **ou depuis n'importe quel pixel de votre écran**, et récupérez son code au format HEX et RGB.
 
## Fonctionnalités
 
- Import d'une image depuis votre ordinateur (PNG, JPG, etc.)
- Sélection de la couleur d'un pixel par simple clic
- **Pipette écran** : piquez la couleur de n'importe quel pixel de l'écran, en temps réel (Échap pour valider)
- **Zoom** centré sur la souris (Ctrl + molette) pour une sélection précise
- Curseur pipette personnalisé au survol de l'image
- Codes couleur au format **HEX** et **RGB**
- Aperçu visuel de la couleur piquée
- **Historique** des dernières couleurs, cliquables pour les re-sélectionner
- Copie du code HEX dans le presse-papier en un clic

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
 
**Depuis une image :** cliquez sur **select image**, choisissez une image, puis cliquez sur le pixel voulu. Utilisez Ctrl + molette pour zoomer.
 
**Depuis l'écran :** cliquez sur **Pick écran**, déplacez la souris n'importe où sur l'écran, puis appuyez sur Échap pour figer la couleur.
 
## Technologies
 
- [Python 3](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — interface graphique
- [Pillow](https://python-pillow.org/) — manipulation d'images
- [PyAutoGUI](https://pyautogui.readthedocs.io/) — capture de la couleur des pixels de l'écran
## À venir
 
- Conversion vers d'autres formats de couleur (HSL, CMYK)
- Export d'une palette de couleurs
- Version exécutable (.exe) lançable sans Python
## Auteur
 
Créé par [Diego2Crocs](https://github.com/Diego2Crocs) dans le cadre de mon apprentissage de Python.