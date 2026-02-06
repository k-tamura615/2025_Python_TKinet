import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='ラベルデス', font=('',20), relief='solid', borderwidth=2)
        self.label.pack()
        self.button = tk.Button(self, text='色変更', command=self.button_click)
        self.button.pack()
        
    def button_click(self):
        self.label.configure(bg='red')
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()