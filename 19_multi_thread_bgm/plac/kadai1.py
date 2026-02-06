import tkinter as tk
import time
import threading
from tkinter import messagebox

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('Hello Tkinter')
        self.create_widgets()
        
    def create_widgets(self): 
        self.label = tk.Label(self, text='カウントダウン')
        self.label.pack()
        
        self.entry = tk.Entry(self)
        self.entry.pack()
        
        self.button = tk.Button(self, text='開始', command=self.button_click)
        self.button.pack()
        
        self.labels = tk.Label(self, text='残り時間：', width=10, height=3, relief='solid', border=1)
        self.labels.pack()
        
    def button_click(self):
        t = threading.Thread(target=self.timer_thread)
        t.start()
        
    def timer_thread(self):
        times = int(self.entry.get())
        while times > 0:
            self.labels.configure(text=f'残り時間：{times}')
            time.sleep(1)
            times -= 1
        self.labels.configure(text='終了')
        if times == 0:
            messagebox.showinfo('終了','時間になりました！')
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()