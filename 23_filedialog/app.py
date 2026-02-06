import tkinter as tk
from tkinter import filedialog
import os

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.button = tk.Button(self, text='ファイルを開く', command=self.button_click)
        self.button.pack()
        
    def button_click(self):
        file_type=[('画像ファイル', '*.jpg;*.ico'), ('PDFファイル', '*.pdf'), ('すべてのファイル', '*')]
        
        dir = os.path.expanduser('~/Downloads')
        
        # ファイルダイアログを開いて選択したファイルの絶対パスを取得
        file_name = filedialog.askopenfilename(filetypes=file_type, initialdir=dir)
        print(file_name)
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()