import edit_mode
import random
import FlashCard
from pathlib import Path


def forward(cd, name):
    for file in cd.iterdir():
        if name == file.name and file.is_dir:
            return file
            
    print("Dossier introuvable ! ")
    return cd


def backward(cd):
    cd = cd.parent
    return cd


def make_directory(cd, name):
    answer = ""
    
    for file in cd.iterdir():
        if name == file.name and file.is_dir():
            while answer != "oui":
                answer = input("Un dossier porte déjà ce nom, voulez vous continuez et l'écraser ? (oui/non) : ")
                if answer == "non":
                    return           
    
    cd = cd / name
    cd.mkdir(exist_ok = True)
    print("Fichier créer avec succès")
  
  
def rename_directory(cd, old_name, new_name):
    old_dir = cd / old_name
    if not old_dir.exists():
        print("Erreur : Dossier introuvable ! ")
        return
    new_dir = cd / new_name
    old_dir.rename(new_dir)
    print("Dossier renommé avec succès ! ")
  
  
def rename_file(cd, old_name, new_name):
    if not old_name.endswith(".txt"):
        old_name += ".txt"
    if not new_name.endswith(".txt"):
        new_name += ".txt"
        
    old_file = cd / old_name
    if not old_file.exists():
        print("Erreur: Fichier introuvable ! ")
        return
    new_file = cd / new_name
    old_file.rename(new_file)
    print("Fichier renommé avec succès")


def remove_directory(cd, name):
    dir_name = cd / name
    if not dir_name.exists():
        print("Erreur : Dossier introuvable !")
    if any(dir_name.iterdir()):
        print("Erreur: Le dossier n'est pas vide !")
        return

    answer = input("Voulez vous vraiment supprimer ce dossier ? (oui/non) :")
    if answer == "oui":
        dir_name.rmdir()
        print("Dossier effacé avec succès ! ")
        return
        
    elif answer == "non":
        return
    else:
        return remove_directory(cd, name)

def remove_file(cd, name):
    if not name.endswith(".txt"):
        name += ".txt"
    file_name = cd / name
    
    if not file_name.exists():
        print("Erreur : Fichier introuvable !")
        return
        
    answer = input("Voulez vous vraiment supprimer ce fichier ? (oui/non) :")
    if answer == "oui":
        file_name.unlink()
        print("Fichier effacé avec succès ! ")
        return
        
    elif answer == "non":
        return
    else:
        return remove_file(cd, name)

    
    
def list_dir(cd):
    for file in cd.iterdir():
        if file.is_file():
            print ("    <F> :", file.name)
        if file.is_dir():
            print("    <D> :", file.name)
    
    
def clear_screen():
    for i in range(40):
        print(" ")
        
def read_content(file_path):
    if not file_path.exists():
        print("Fichier introuvable !" )
        return
    file = open(file_path, 'r')
    file = file.read().split("\n")
    for element in file:
        print(element)

     
     

def main():
    cd = Path.cwd()
    while True:
        answer = input(f"{cd}  : ")
        if answer.startswith("cd "):
            if answer.split(" ")[1] == "..":
                cd = backward(cd)
            else:
                cd = forward(cd, answer.split(" ")[1])
                
        elif answer == "ls":
            list_dir(cd)
            
        elif answer.lower().startswith("mkdir"):
            make_directory(cd, answer.split(" ")[1])
            
        elif answer.lower().startswith("rn"):
            try:
                if answer.lower().split(" ")[1] == "-d":
                    rename_directory(cd, answer.split(" ")[2], answer.split(" ")[3])
                elif answer.lower().split(" ")[1] == "-f":
                    rename_file(cd, answer.split(" ")[2], answer.split(" ")[3])
                else:
                    print("Erreur : argument manquant ! ")
            except IndexError:
                print("Erreur : argument manquant !")

        elif answer.startswith("rm ") or answer.startswith("del "):
            try:
                if answer.lower().split(" ")[1] == "-d":
                    remove_directory(cd, answer.split(" ")[2])
                elif answer.lower().split(" ")[1] == "-f":
                    remove_file(cd, answer.split(" ")[2])
                else:
                    print("Erreur : argument manquant ! ")
            except IndexError:
                print("Erreur : argument manquant !")
            
        elif answer.startswith("cat ") or answer.startswith("type "):
            
            if "cat " in answer :
                if len(answer) < 5:
                    print("Erreur: Argument manquant ! ")
                else: read_content(cd / answer[4:])
            elif len(answer) < 6:
                print("Erreur : Arguement manquant ! ")
            else:
                read_content(cd / answer[5:])
                
        elif answer == "exit" or answer == "quit":
            break
        
        elif answer == "edm":
            edit_mode.main(cd)
            
        elif answer.startswith("exe "):
            if len(answer) < 5:
                print("Erreur : Argument manquant ! ")
            else:
                FlashCard.main(cd / answer[4:])
                
        elif answer == "cls":
            clear_screen()
            
        else:
            print("Commande inconnue !")


    print("Fin de programme")





    
    