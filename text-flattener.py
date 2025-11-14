import sys
import tkinter as tk
from tkinter import filedialog
import pyperclip as clip

sys.stdout.reconfigure(encoding='utf-8')

def copy_text(text): # Copy formatted text to clipboard
    clip.copy(text)
    print(f"Text has been copied to the clipboard")
    input("Press ENTER to exit\n")

def format_text(file): # Stringify all lines, removing the natural \n and inserting a written \n
    text = ""
    for line in file:
        text += line.replace('\n','').replace('\"','\\"') + '\\n' #! strings are immutable in python, dumbass
    copy_text(text)

def manage_file(file_txt): # If a file was inserted in any way
    with open (f"{file_txt}", "r", encoding='utf-8') as f:
        format_text(f)

if len(sys.argv) < 2: # If the file isn't dragged and dropped in the program
    root = tk.Tk()
    root.withdraw()

    file_txt = filedialog.askopenfilename(
    title="Open a txt file",
    filetypes=[("txt file", "*.txt")]
    )
    if not file_txt: # If no file is inserted, input them all manually
        print("No file has been added.\nType line per line, press CTRL + Z to end")
        f = sys.stdin.readlines() # returns a list 
        format_text(f)
    else:
        manage_file(file_txt)
    
else: # If the file is dragged and dropped in the program
    file_txt = sys.argv[1]
    manage_file(file_txt)




