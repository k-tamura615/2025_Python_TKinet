import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='色が変わるよ', relief='solid', borderwidth=1, bg='yellow', width=40, height=20)
        self.label.pack(pady=40)

        
        self.label.bind('<Enter>', self.enter_event)
        self.label.bind('<Leave>', self.leave_event)
        
 
    def enter_event(self, event):
        self.label.configure(bg='red')
        
    def leave_event(self, event):
        self.label.configure(bg='yellow')
        
    
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()