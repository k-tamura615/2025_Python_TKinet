import tkinter as tk
class NextPage2(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        master.geometry('400x400')
        master.title('完了画面')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='登録が完了しました')
        self.label.pack()
        

        
        self.button = tk.Button(self, text='登録画面へ戻る', command=self.next_page)
        self.button.pack()
        
    def next_page(self):
        
        self.destroy()  
        from kadai2_main import Application
        Application(self.master)   
            
if __name__ == '__main__':
    root = tk.Tk()
    app = NextPage2(root)
    root.mainloop()