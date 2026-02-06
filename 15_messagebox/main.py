import tkinter as tk
from tkinter import messagebox

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.button = tk.Button(self, text='Click', command=self.button_click)
        self.button.pack()
        
    def button_click(self):
        messagebox.showinfo('info','ボタンが押された！！')        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()