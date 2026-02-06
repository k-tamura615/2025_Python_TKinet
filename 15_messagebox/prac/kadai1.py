import tkinter as tk
from tkinter import messagebox

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='じゃんけん')
        self.label.pack()
        
        self.button1 = tk.Button(self, text='グー', command=self.button_click1)
        self.button2 = tk.Button(self, text='チョキ', command=self.button_click2)
        self.button3 = tk.Button(self, text='パー', command=self.button_click3)
        self.button1.pack()
        self.button2.pack()
        self.button3.pack()
        
        
    def button_click1(self):
        messagebox.showinfo('じゃんけん', 'グー')
    
    def button_click2(self):
        messagebox.showinfo('じゃんけん', 'チョキ')
    
    def button_click3(self):
        messagebox.showinfo('じゃんけん', 'パー')
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()