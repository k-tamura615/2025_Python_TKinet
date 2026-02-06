import tkinter as tk
from tkinter import messagebox
from next_page import NextPage

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        
        master.geometry('400x400')
        master.title('hello tkinter')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.label = tk.Label(self, text='Top', bg='yellow')
        self.label.pack()
        
        # ラベルを追加して入力フィールドを分かりやすく
        tk.Label(self, text="名前:").pack()
        self.name_entry = tk.Entry(self)
        tk.Label(self, text="年齢:").pack()
        self.age_entry = tk.Entry(self)
        self.name_entry.pack()
        self.age_entry.pack()
        
        self.button = tk.Button(self, text='次へ', command=self.next_page)
        self.button.pack()
        
    def next_page(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        
        # 入力値のバリデーション
        if not name or not age:
            messagebox.showerror('エラー', '名前と年齢を入力してください')
            return
            
        try:
            age = int(age)
            if age < 0:
                messagebox.showerror('エラー', '年齢は正の数を入力してください')
                return
        except ValueError:
            messagebox.showerror('エラー', '年齢は数値を入力してください')
            return
            
        self.name = name
        self.age = age
        
        self.destroy()
        NextPage(self.master)      
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()