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
        self.label = tk.Label(self, text='ここをダブルクリック！', relief='solid', borderwidth=1)
        self.label.pack(pady=40)
        
        self.label.bind('<Double-Button-1>', self.click_event)
        
    def click_event(self, event):
        messagebox.showinfo('マウスイベント', 'ダウブルクリック！')
        
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()