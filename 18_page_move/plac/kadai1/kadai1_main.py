import tkinter as tk
from kadai1_next import NextPage
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='ページ１', bg='yellow')
        self.label.pack()
        

        
        self.button = tk.Button(self, text='ページ２へ', command=self.next_page)
        self.button.pack()
        
    def next_page(self):
        
        self.destroy()  
        
        NextPage(self.master)   
            
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()