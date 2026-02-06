import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='あなたの性別を教えてください')
        self.label.pack()
        self.radio_status = tk.IntVar()
        self.radio1 = tk.Radiobutton(self, text='男', variable=self.radio_status, value=1)
        self.radio2 = tk.Radiobutton(self, text='女', variable=self.radio_status, value=2)
        self.radio3 = tk.Radiobutton(self, text='未回答', variable=self.radio_status, value=3)
        self.radio1.pack(anchor='w')
        self.radio2.pack(anchor='w')
        self.radio3.pack(anchor='w')
        self.button = tk.Button(self, text='決定', command=self.button_click)
        self.button.pack(anchor='e')
    def button_click(self):
        self.radio_status.get()
        if self.radio_status.get() == 1:
            print('あなたは男性です。')
        elif self.radio_status.get() == 2:
            print('あなたは女性です。')
        elif self.radio_status.get() == 3:
            print('私は性別を答えたくありません。')
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()