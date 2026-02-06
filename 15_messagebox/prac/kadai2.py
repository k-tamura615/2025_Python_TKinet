import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()

        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='初期値です')
        self.button = tk.Button(self, text='値を変更する', command=self.button_click)
        self.label.pack()
        self.button.pack()
        
    def button_click(self):
        x = simpledialog.askstring('入力', '変更後の値を入力してください')
        if x == '':
            messagebox.showinfo('error','値を入力してください')
        else:
            input = x
            self.label.configure(text = input)
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()