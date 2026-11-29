[app]

# Titre de l'application
title = LCPC Chaussee

# Nom du package (minuscules, sans espaces ni accents)
package.name = lcpcchaussee

# Domaine inverse : mets le tien avant publication
package.domain = org.lcpc

# Dossier contenant main.py
source.dir = .

# Extensions de fichiers incluses dans l'APK
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf

# Dossiers a exclure
source.exclude_dirs = tests, bin, venv, .git, .github, .buildozer

# Version
version = 0.1

# Dependances Python (KivyMD 1.1.1 = API MDRaisedButton / MDTopAppBar)
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.2.1,kivymd==1.1.1,sdl2_ttf==2.0.15,pillow

# Orientation
orientation = portrait

# Plein ecran (0 = barre de statut visible)
fullscreen = 0

# Icone et ecran de demarrage (decommente apres avoir cree icon.png en 512x512)
#icon.filename = %(source.dir)s/icon.png
#presplash.filename = %(source.dir)s/logo.jpg

# Permissions Android (ajoute INTERNET si l'app utilise le reseau)
android.permissions = INTERNET

# Version de l'API Android
android.api = 33
android.minapi = 21
android.ndk = 25b

# Architecture (arm64-v8a suffit pour les telephones recents)
android.archs = arm64-v8a

# Accepter automatiquement les licences du SDK (obligatoire en CI)
android.accept_sdk_license = True

# Sauvegarde automatique Android
android.allow_backup = True

# Format du fichier genere en mode debug
android.debug_artifact = apk


[buildozer]

# Niveau de logs (0 = erreurs, 1 = infos, 2 = debug)
log_level = 2

# Avertir si lance en root
warn_on_root = 1
