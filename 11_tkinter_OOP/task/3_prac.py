import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.labele = tk.Label(self, text='私の好きなスイーツは何でしょう？下の４つから選んでみてね')
        self.labele.grid(row=0, column=0, columnspan=3)
        
        self.button1 = tk.Button(self, text='ティラミス', command=self.button1_click)
        self.button1.grid(row=1, column=0)
        
        self.button2 = tk.Button(self, text='モンブラン', command=self.button2_click)
        self.button2.grid(row=1, column=2)
        
        self.button3 = tk.Button(self, text='マカロン', command=self.button2_click)
        self.button3.grid(row=2, column=0)
        
        self.button4 = tk.Button(self, text='ショートケーキ', command=self.button2_click)
        self.button4.grid(row=2, column=2)
        
    def button1_click(self):
        print('正解')
    
    def button2_click(self):
        print('不正解')
        
    
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()