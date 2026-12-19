# ABSOLUTE – The Unwinnable Game (Android)

Ce dossier contient le **projet Android Kivy**, pas encore le fichier APK compilé.

## Compiler l'APK
La compilation Android avec Buildozer est prévue pour Linux (ou WSL2 sous Windows) et nécessite Android SDK/NDK, Java et une connexion Internet pour télécharger les dépendances.

Dans le dossier du projet :

```bash
python3 -m pip install --user buildozer
buildozer android debug
```

Le premier lancement est long : Buildozer télécharge et prépare les outils Android. À la fin, l'APK apparaît dans `bin/`.

## Tester sur Android
Transfère l'APK compilé sur ton téléphone, ouvre-le et autorise l'installation depuis cette source si Android le demande.

## Note
Le moteur garde un nombre secret fixe pendant toute la partie. Une bonne réponse gagne immédiatement. Les statistiques sont conservées pendant l'exécution, mais pas encore sauvegardées après fermeture.
