import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        master.bind("<KeyRelease>",self.key_event)
        
        self.create_widgets()
        
    def create_widgets(self):
        self.label = tk.Label(self, text='hello')
        self.label.pack()
        
    def key_event(self, event):
        if event.keysym == 'Return':
            self.label.configure(text='Enter kye pressed')
        print(event.keysym)  
            
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()