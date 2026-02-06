import tkinter as tk
from kadai2_next1 import NextPage
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        master.geometry('400x400')
        master.title('登録画面')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='登録フォーム')
        self.label.grid(row=0, column=0)
        
        self.label = tk.Label(self, text='ID')
        self.label.grid(row=1, column=0) 
        self.id_entry = tk.Entry(self)
        self.id_entry.grid(row=1,column=1)
        self.label = tk.Label(self, text='name')
        self.label.grid(row=2, column=0)
        self.name_entry = tk.Entry(self)
        self.name_entry.grid(row=2,column=1)
        self.label = tk.Label(self, text='age')
        self.label.grid(row=3, column=0)
        self.age_entry = tk.Entry(self)
        self.age_entry.grid(row=3,column=1)

        
        self.button = tk.Button(self, text='登録', command=self.next_page)
        self.button.grid(row=4,column=1)
        
    def next_page(self):
        use_id = self.id_entry.get()
        use_name = self.name_entry.get()
        use_age = self.age_entry.get()
        
        self.destroy()  
        
        NextPage(self.master, use_id, use_name, use_age)   
            
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()