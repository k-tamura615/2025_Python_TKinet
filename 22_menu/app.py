import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        
        self.create_widgets()
        
    def create_widgets(self):
        menubar = tk.Menu(self.master)
        
        self.master.configure(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        edit_menu = tk.Menu(menubar, tearoff=0)
        help_menu = tk.Menu(menubar, tearoff=0)
        
        
        menubar.add_cascade(label='ファイル', menu=file_menu)
        menubar.add_cascade(label='編集', menu=edit_menu)
        menubar.add_cascade(label='ヘルプ', menu=help_menu)
        
        file_menu.add_command(label='新規', command=self.new_file)
        file_menu.add_command(label='開く', command=self.open_file)
        edit_menu.add_command(label='コピー', command=self.copy_command)
        edit_menu.add_command(label='貼り付け', command=self.other_command)
        edit_menu.add_command(label='戻る', command=self.other_command)
        help_menu.add_command(label='問い合わせ', command=self.other_command)
        help_menu.add_command(label='Q&A', command=self.other_command)
        help_menu.add_command(label='リリースノート', command=self.other_command)
        
        save_menu = tk.Menu(file_menu, tearoff=0)
        file_menu.add_cascade(label='保存', menu=save_menu)
        save_menu.add_command(label='上書き保存', command=self.other_command)
        save_menu.add_command(label='新しいファイルで保存', command=self.other_command)
        
        self.label = tk.Label(self, text='メニューサンプル')
        self.label.pack()
        
    def new_file(self):
        self.label.configure(text='「新規」が実行されました')
    def open_file(self):
        self.label.configure(text='「開く」が実行されました')
    def copy_command(self):
        self.label.configure(text='「コピー」が実行されました')
    def other_command(self):
        self.label.configure(text='その他のコマンドが実行されました')
        
        
        
        
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()