import tkinter as tk
from tkinter import messagebox

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        master.bind("<KeyRelease>",self.key_event)
        
        self.create_widgets()
        
    def create_widgets(self):
        self.label = tk.Label(self, text='キーを押してね', bd=2, relief="solid")
        self.label.pack()
        
    def key_event(self, event):
        messagebox.showinfo("入力","キーイベントが発生しました。")
            
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()