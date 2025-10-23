import edit_mode
import random
import navigation_mode
from pathlib import Path

def main(file_path):
    if not file_path.exists():
        print("Fichier introuvable !" )
        return
    question_file = open(file_path, 'r')
    question_file = question_file.read().split("\n")
    
    answer_file = "R_" + file_path.name[2:]
    answer_path = file_path.parent / answer_file
    
    answer_file = open(answer_path, 'r')
    answer_file = answer_file.read().split("\n")
        
    while len(question_file) > 0:
        navigation_mode.clear_screen()
        indice = random.randint(0, len(question_file) - 1)
        question = question_file[indice]
        question_file.pop(indice)
        print(question)
        skip = input("Appuyer sur une entrer pour afficher la réponse : ")
        answer = answer_file[indice]
        answer_file.pop(indice)
        print(f"{question}  {answer}")
        skip = input("Appuyer sur entrer pour afficher la prochaine question : ")
    
    while True:
        answer = input("Plus aucune question restante, voulez vous  recommencer ? (oui/non) ")
        if answer.lower() == "oui" :
            return main(file_path)
        elif answer.lower() == "non":
            return
        else:
            print("Réponse incorrect !")
        
