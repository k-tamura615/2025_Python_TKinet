import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='ID', )
        self.label.grid(row=0, column=0)
        self.entry1 = tk.Entry(self, width=30)
        self.entry1.grid(row=0, column=1)
        
        self.label = tk.Label(self, text='PW')
        self.label.grid(row=1, column=0)
        self.entry2 = tk.Entry(self, width=30, show='*')
        self.entry2.grid(row=1, column=1)
        
        self.button = tk.Button(self, text='ログイン', command=self.button_click)
        self.button.grid(row=2, column=0, columnspan=2, pady=10, sticky='e')
        
    def button_click(self):
        ID = self.entry1.get()
        print(ID)
        PASSWORD = self.entry2.get()
        print(PASSWORD)
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()