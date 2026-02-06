import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='何か入力して表示ボタンを押してください', font=('',0,'normal','roman'))
        self.label.pack()
        self.entry = tk.Entry(self, width=30)
        self.entry.pack()
        self.button = tk.Button(self, text='表示', command=self.button_click)
        self.button.pack()
    
    def button_click(self):
        input = self.entry.get()
        print(input)
        
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()