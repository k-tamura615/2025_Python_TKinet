import tkinter as tk

class Application(tk.Frame):
    def __init__(self,master):
        super().__init__(master)
        self.pack() # 自分自身Packする
        master.geometry('400x400')
        master.title('Hello Tkinter')
        self.create_widgets()
        
    def create_widgets(self):
        self.button = tk.Button(self,text='Click',command=self.button_click)
        self.button.pack()
        
        self.label1 = tk.Label(self,text='A' , bg='red')
        self.label2 = tk.Label(self,text='b' ,bg='green')
        self.label3 = tk.Label(self,text='c' ,bg='yellow')
        
        self.label1.pack(side ='left')
        self.label2.pack(side='left')
        self.label3.pack(side='left')
        
    def button_click(self):
        print('押されたよ')
        # self.button.configure(text='押されたよ')

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop() 
