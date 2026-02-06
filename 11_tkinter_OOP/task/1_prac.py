import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.button1 = tk.Button(self, text='ボタン１', bg='red')
        self.button2 = tk.Button(self, text='ボタン２', bg='green')
        self.button3 = tk.Button(self, text='ボタン３', bg='blue')
        
        self.button1.pack(pady=40)
        self.button2.pack(pady=40)
        self.button3.pack(pady=40)
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()