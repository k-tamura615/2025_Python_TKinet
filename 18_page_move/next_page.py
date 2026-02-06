import tkinter as tk

class NextPage(tk.Frame):
    def __init__(self, master, name=None, age=None):  # デフォルト値を追加
        super().__init__(master)
        self.master = master
        self.name = name if name else "名前なし"  # デフォルト値の処理
        self.age = age if age else "年齢なし"    # デフォルト値の処理
        self.pack()
        master.geometry('400x400')
        master.title('NextPage')
        self.create_widgets()
        
    def create_widgets(self):
        self.label = tk.Label(self, text='次のページ', bg='skyblue')
        self.label.pack()

        # ラベルをより分かりやすく表示
        self.name_label = tk.Label(self, text=f"名前: {self.name}")
        self.age_label = tk.Label(self, text=f"年齢: {self.age}")
        self.name_label.pack()
        self.age_label.pack()
        
        self.return_button = tk.Button(self, text='戻る', command=self.return_event)
        self.return_button.pack()
    
    def return_event(self):  # インデントを修正
        from app import Application
        self.destroy()
        Application(self.master)

if __name__ == '__main__':
    root = tk.Tk()
    app = NextPage(root)  # テスト用にデフォルト値で実行可能
    root.mainloop()