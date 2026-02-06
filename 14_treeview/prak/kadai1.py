import tkinter as tk
from tkinter import ttk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='Treeview Sample')
        self.label.pack()

        self.treeview = ttk.Treeview(self, show='headings', height=5)
        self.treeview.pack()
        
        header = ('id', 'mail', 'name', 'gender')
        self.treeview.configure(columns=header)
        
        self.treeview.heading('id',text='ID')
        self.treeview.heading('mail',text='メール')
        self.treeview.heading('name',text='名前')
        self.treeview.heading('gender',text='性別')
        
        self.treeview.column('id', width=30)
        self.treeview.column('mail', width=200)
        self.treeview.column('name', width=100)
        self.treeview.column('gender', width=30)
        
        data1 = ('001', 'user1@morijyobi.ac.jp','岩手太郎', 25, '男')
        data2 = ('002', 'user2@morijyobi.ac.jp','秋田次郎', 30, '男')
        data3 = ('003', 'user3@morijyobi.ac.jp','青森三郎', 35, '男')
        data4 = ('004', 'user4@morijyobi.ac.jp','宮城花子', 40, '女')
        data5 = ('005', 'user5@morijyobi.ac.jp','山形里美', 45, '女')
            
        self.treeview.insert('', index='end', values=data1)
        self.treeview.insert('', index='end', values=data2)
        self.treeview.insert('', index='end', values=data3)
        self.treeview.insert('', index='end', values=data4)
        self.treeview.insert('', index='end', values=data5)
        

        
        
    
        self.button = tk.Button(self, text='表示', command=self.buttonclick)
        self.button.pack()
        self.label = tk.Label(self, text='')
        self.label.pack()
    
    def buttonclick(self):
        a = self.treeview.selection()
        d = self.treeview.item(a, option='values')
        self.label.configure(text=f'{d[2]}が選択されています。')
        print(d[2])
                
        
    
    
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()