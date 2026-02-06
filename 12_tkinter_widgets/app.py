import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack() # 自分自身Packする
        master.geometry('400x400')
        master.title('Hello Tkinter')
        self.create_widgets()
    
    def create_widgets(self):
        self.label = tk.Label(self, text='ラベルです', 
                              bg='blue', fg='yellow')
        self.label.pack()
        self.label2 = tk.Label(self, text='Hello Tkinter', bg='blue', 
                               width=100, 
                               font=('', 0, 'normal', 'roman', 'underline'))
        self.label2.pack()
        self.button = tk.Button(self, text='Click', command=self.button_click)
        self.button.pack()
        self.name_entry = tk.Entry(self, width=30)
        self.name_entry.pack()

    def button_click(self):
        self.label.configure(text='押されたよ')
        self.button.configure(state='disabled')
        value = self.name_entry.get()
        print(value)




if __name__ == '__main__':
    root = tk.Tk() # ウィンドウクラスのインスタンス作成
    app = Application(master=root)
    app.mainloop()






