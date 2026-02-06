import tkinter as tk
from kadai2_next2 import NextPage2
class NextPage(tk.Frame):
    def __init__(self, master, use_id, use_name, use_age):
        super().__init__(master)
        self.master = master
        self.use_id = use_id
        self.use_name = use_name
        self.use_age = use_age
        self.pack()
        master.geometry('400x400')
        master.title('確認画面')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='下記の内容で登録しますか？')
        self.label.pack()
        self.label = tk.Label(self, text=f'ID:{self.use_id}')
        self.label.pack()
        self.label = tk.Label(self, text=f'名前:{self.use_name}')
        self.label.pack()
        self.label = tk.Label(self, text=f'年齢:{self.use_age}')
        self.label.pack()
        
        self.button = tk.Button(self, text='登録', command=self.next_page)
        self.button.pack()
        
    def next_page(self):
        
        self.destroy()  
        
        NextPage2(self.master)   
            
if __name__ == '__main__':
    root = tk.Tk()
    app = NextPage(root)
    root.mainloop()