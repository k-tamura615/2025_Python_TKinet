import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        
        master.geometry('400x200')
        master.title('メニューサンプル')
        
        self.create_widgets()
        
    def create_widgets(self):
        menubar = tk.Menu(self.master)
        self.master.configure(menu=menubar)
        
        
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label='新規ファイル', command=lambda: self.update_label('新規ファイル'))
        file_menu.add_command(label='上書き保存', command=lambda: self.update_label('上書き保存'))
        file_menu.add_command(label='名前を付けて保存', command=lambda: self.update_label('名前を付けて保存'))
        menubar.add_cascade(label='ファイル', menu=file_menu)
        
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label='切り取り', command=lambda: self.update_label('切り取り'))
        edit_menu.add_command(label='コピー', command=lambda: self.update_label('コピー'))
        edit_menu.add_command(label='貼り付け', command=lambda: self.update_label('貼り付け'))
        menubar.add_cascade(label='編集', menu=edit_menu)
        
        select_menu = tk.Menu(menubar, tearoff=0)
        select_menu.add_command(label='すべて選択', command=lambda: self.update_label('すべて選択'))
        select_menu.add_command(label='選択の解除', command=lambda: self.update_label('選択の解除'))
        menubar.add_cascade(label='選択', menu=select_menu)
        
        # ラベルの作成
        self.label = tk.Label(self, text='選択されたメニュー: なし', font=("Arial", 14))
        self.label.pack(pady=50)
        
    def update_label(self, text):
        self.label.configure(text=f'選択されたメニュー: {text}')
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()
