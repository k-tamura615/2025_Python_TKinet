import tkinter as tk
import tkinter.ttk as ttk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='好きな食べ物を選んでください。')
        self.label.pack()
        self.label = tk.Label(self, text='なければ入力してください')
        self.label.pack()
        list = ['りんご', 'いちご', 'もも', 'すいか','みかん', 'ぶどう', 'メロン', 'バナナ','なし']
        self.combo = ttk.Combobox(self, values=list)
        self.combo.pack()
        self.button = tk.Button(self, text='決定', command=self.button_click)
        self.button.pack()
        
    def button_click(self):
        print('あなたの砂食べ物は'+self.combo.get()+'ですね？')
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()