"""
Python Automation V1
"""

#CODE BY must4ph4 F4sk4
from pathlib import Path
import shutil

test = Path.home() / 'Downloads'
test.mkdir(exist_ok=True)
categories = {
    'images': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'},
    'documents': {'.pdf', '.doc', '.docx', '.txt', '.odt'},
    'videos': {'.mp4', '.avi', '.mkv', '.mov', '.flv'},
    'audio': {'.mp3', '.wav', '.flac', '.aac', '.ogg'},
    'archives': {'.zip', '.rar', '.7z', '.tar', '.gz'}
}


for fichier in test.iterdir():

    if fichier.is_file():
        categories_name = None
        for nom_categorie, extensions in categories.items():
            if fichier.suffix.lower() in extensions:
                categories_name = nom_categorie
                break
        if categories_name:
            dossier_destination = test / categories_name
            dossier_destination.mkdir(exist_ok=True)


        try:
            shutil.move(str(fichier), str(dossier_destination /fichier.name))
            print(f" {fichier.name} {categories_name}")
        except PermissionError:
            print(f" Permission refusée pour {fichier.name}")
        except FileExistsError:
            print(f' {fichier.name} existe deja dans {categories_name}')
        except Exception as e:
            print(f'erreur pour {fichier.name}: {e}')
