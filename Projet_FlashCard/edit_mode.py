from pathlib import Path

def add(liste):
    add = input("Entrer l'élément à ajouter ( taper tiret du 6 pour annuler) : ")
    if add == "-":
        return 0
    else:
        liste.append(add)
        print("Elément ajouté avec succès !")
        
        
def supp(liste):
    if len(liste) == 0:
        print("La liste est déjà vide ! ")
        return
    
    supp_temp = input("Entrer le numéro de l'élément à supprimer (tiret du 6 pour annuler: ")
    if supp_temp == "-":
        return 
    elif supp_temp.isdigit() and int(supp_temp) <= len(liste) and int(supp_temp) > 0:
        a = liste.pop(int(supp_temp )-1)
        print('"',a,'"', "a bien été retiré")
    else:
        print("Veuillez afficher un nombre valide ! ")
        supp(liste)
        
        
def modif_element(liste):
    if len(liste) == 0:
        print("La liste est vide ! ")
        return
    
    element = input("Quel est le numéro de l'élément à modifier ( tiret du 6 pour annuler ) : ")

    if element == "-":
        return 
    elif element.isdigit() and int(element) <= len(liste) and int(element) > 0:
        element_modif = input("Entrer la modification : ")
        liste[(int(element )-1)] = element_modif
        print("L'élément à bien été remplacé par", element_modif)
    else:
        print("Veuillez afficher un nombre valide ! ")
        modif_element(liste)
        
def affichage_liste(liste, mode_vertical):
    if liste == []:
        print("La liste est vide ! ")
    if mode_vertical == True: 
        for i in range(len(liste)):
            print(f"{i + 1}: {liste[i]} ")
    else:
        print(liste)
        
def affichage_HUD(HUD):
    if HUD == True:
        print("Appuyer sur les touches suivante pour:")
        print("0: Sortir de l'édit mode  ")
        print("1: Ajouter un élément dans la liste")
        print("2: Supprimer un élément dans la liste")
        print("3: Afficher la liste")
        print("4: Vider la liste")
        print("5: Changer de mode d'affichage (vertical/horizontal)")
        print("6: Activer/Désactiver l'HUD")
        print("7: Modifier un élément ")
        print("8: Sauvegarder la liste dans un fichier.txt")
        print("9: Importer une liste à partir d'un fichier txt")

def save_liste(liste, cd):
    if liste == []:
        print("La liste est vide ! ")
        return
    
    choice = input("Voulez vous vraiment sauvegarder la liste dans un fichier ? (oui/non) : ")
    if choice.lower() == "oui":
        name = input("Quel nom voulez donner au fichier : ")
        if not name.endswith(".txt"):
            name += ".txt"
        
        print(cd)
        cd = cd / name
        if cd.exists():
            answer = input("Un fichier du même nom à été trouvé, voulez vous continuez et l'écraser ? (oui/non) : ")
            if answer != "oui":
                return False
            
        file = open(cd, "w")
        for i in range(len(liste)-1):
            file.write(f'{liste[i]}\n')
        file.write(liste[len(liste)-1])
        file.close()
        
        return True
    
    elif choice.lower() == "non":
        return
    else:
        print("Veuillez écrire une réponse correct !")
        save_liste(liste, cd)
        
        
def importing_liste(cd):
    files_in_dir = []
    
    #Vérifie si au moins un fichier .txt est trouvé dans le dossier
    for file in cd.iterdir():
        if file.is_file() and file.name.endswith(".txt"):
            files_in_dir.append(file.name)
    if files_in_dir == []:
        print("Aucune sauvegarde n'a été trouvé ! ")
        return False
    
    
    answer = input("Voulez vous vraiment importer une liste ? (oui/non) : ")
    if answer.lower() == "oui":
        print("Voici les fichiers sauvegarde disponible : ")
        for file in files_in_dir:    #Affiche les fichiers .txt présent 
            print("   ",file)
        
        name = input("Quel est le nom du fichier sauvegarde (n'oubliez pas le .txt à la fin !) : ")
    
        
        #Vérifie que le nom donné par l'utilisateur est correct 
        if not name in files_in_dir: 
            print("Aucun fichier trouvé avec ce nom ! ")
            return importing_liste(cd)
       
        file = open(cd / name, 'r')
        file = file.read().split("\n")
        imported_list = file
        print("Liste importé avec succès ! ")
        return imported_list
    
    elif answer.lower() == "non":
        return False
    else:
         return importing_liste(cd)
      
def main(cd):
    liste = []
    mode_vertical = True
    leave = False
    HUD = True
    
    while leave == False:
        affichage_HUD(HUD)
        answer = input("Votre réponse : ")
        while (len(answer) != 1) or not (answer.isdigit()) or (int(answer) > 9):
            answer = input("Veuillez entrer un nombre valide : ")
 
        if answer == "0":
            answer = input("Êtes vous sûr de vouloir arrêter le programme ? (oui/non) : ")
            if answer.lower() == "oui":
                leave = True
           
        elif answer == "1" :
            add(liste)
            
        elif answer == "2":
            supp(liste)
            
        elif answer == "3":
            affichage_liste(liste, mode_vertical)
            
        elif answer == "4":
            liste = []
            print("La liste à été vidé avec succès ! ")
            
        elif answer == "5":
            mode_vertical = not mode_vertical
            print("Mode vertical activé !" if mode_vertical is True else "Mode horizontal activé !")
            
        elif answer == "6":
            HUD = not HUD
            print("HUD activé !" if HUD is True else "HUD désactivé !")
            
        elif answer == "7":
            modif_element(liste)
            
        elif answer == "8":
            if save_liste(liste, cd) is True:
                print("Liste sauvegarder avec succès")

        elif answer == "9":
            temp_imported_liste = importing_liste(cd)
            if temp_imported_liste != False:
                liste = temp_imported_liste
                
    print("Vous avez quitté l'edit mode ")

            
            
        
        
        

