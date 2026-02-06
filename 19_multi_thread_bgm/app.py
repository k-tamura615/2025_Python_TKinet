import tkinter as tk
import time
import threading

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='カウントダウン')
        self.label.pack()
        
        self.button = tk.Button(self, text='開始', command=self.button_click)
        self.button.pack()
        
    def button_click(self):
        t = threading.Thread(target=self.timer_thread, args=(10,))
        t.start()
    
    def timer_thread(self,c):
        count = c
        while count > 0:
            self.label.configure(text=count)
            time.sleep(1)
            count -= 1
        self.label.configure(text='終了')

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()