import tkinter as tk
from tkinter import messagebox

if __name__ == '__main__':
    root = tk.Tk()
    root.title("初めてのGUIアプリ")
    root.geometry("1200x600")
    root.resizable(False, False)
    button = tk.Button(root, text= "押してみてね", command = lambda:print("押されたよ"))
    button.pack()
    
    
    root.mainloop()