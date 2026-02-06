import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='Click', relief='solid', borderwidth=1)
        self.label.pack(pady=40)
        self.label2 = tk.Label(self, text='Click', relief='solid', borderwidth=1)
        self.label2.pack(pady=40)
        self.label3 = tk.Label(self, text='Click', relief='solid', borderwidth=1)
        self.label3.pack(pady=40)
        
        self.label.bind('<Button-1>', self.click_event)
        self.label2.bind('<Button-1>', self.click_event)
        self.label3.bind('<Button-1>', self.click_event)
        
        self.label.bind('<Enter>', self.enter_event)
        
    def click_event(self, event):
        # self.label.configure(bg='red')
        event.widget.configure(bg='red')
        
    def enter_event(self, event):
        self.label.configure(fg='white')
    
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()