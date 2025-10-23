FlashCard CLI Project

A simple command-line flashcard and file navigation system built in Python. This project allows you to create, edit, navigate, and use text-based flashcards directly from your terminal. It features three interactive modules: Navigation Mode – browse directories, manage files/folders, and launch other modes; Edit Mode – create and modify lists or flashcard files; FlashCard Mode – study your flashcards interactively with randomized questions.

Project Structure:

* navigation_mode.py : main CLI interface (acts like a mini shell)
* edit_mode.py : interactive editor for creating and managing lists
* FlashCard.py : flashcard game logic (Q&A mode)

Requirements:

* Python 3.8 or later
* No external dependencies (only Python standard library)

How to Run:

1. Clone the repository:
   git clone [https://github.com/spectral-phenix/flashcard-cli.git](https://github.com/spectral-phenix/flashcard-cli.git)
   cd flashcard-cli
2. Launch the main interface:
   python launch.py
3. Use built-in commands to navigate, create flashcards, or start the quiz mode.

Main Features

Navigation Mode (navigation_mode.py):
This is a mini command-line file explorer with custom commands.

Commands:

* ls : list directories and files
* cd <folder> : enter a subfolder
* cd .. : go back to parent directory
* mkdir <name> : create a new directory
* rn -d <old> <new> : rename a directory
* rn -f <old> <new> : rename a file
* rm -d <name> : delete a directory (if empty)
* rm -f <name> : delete a file
* cat <file> : display file content
* edm : enter Edit Mode
* exe <file> : start FlashCard Mode with a selected question file
* cls : clear the terminal screen
* exit : quit the program

Edit Mode (edit_mode.py):
An interactive tool for creating and editing lists (used for flashcards or general note-taking). You can:

* Add, remove, or modify list items
* Display lists vertically or horizontally
* Save lists to .txt files
* Import existing lists
* Enable or disable on-screen help (HUD)
  Saved files can be used later as question or answer sets for flashcards.

FlashCard Mode (FlashCard.py):
Use this mode to study your flashcards interactively.
How it works:

* Reads a question file (for example Q_vocabulary.txt)
* Automatically pairs it with the corresponding answer file (R_vocabulary.txt)
* Displays random questions and their answers
* Option to restart after finishing all questions

Example Workflow:

1. Start launch.py
2. Create a new list using edm
3. Save it as Q_history.txt
4. Create another list for answers named R_history.txt
5. In navigation mode, type: exe Q_history.txt
6. Start studying your flashcards

Tips:

* Keep question and answer files in the same directory
* Use naming convention Q_ for questions and R_ for answers
* You can use the editor to create and manage both files

Author:
Developed by spectral-phenix alias Elvin.T
Feel free to contribute, report issues, or suggest improvements.

License:
This project is released under the MIT License.

---


