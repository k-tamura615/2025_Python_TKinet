import tkinter as tk
from kadai1_auth import login
from kadai1_register_user import RegisterUser
from menu import Menu

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master, width=400, height=400)
        self.pack()

        master.geometry('400x400')
        master.title('ログイン')

        self.create_widgets()

    def create_widgets(self):
        # IDとパスワードの入力ラベル
        self.id_label = tk.Label(self, text='ID:')
        self.id_label.place(x=120, y=20)
        self.pw_label = tk.Label(self, text='パスワード:')
        self.pw_label.place(x=120, y=50)

        # 入力欄
        self.id_entry = tk.Entry(self)
        self.id_entry.place(x=160, y=20)
        self.pw_entry = tk.Entry(self, show='*')
        self.pw_entry.place(x=160, y=50)

        # ログインボタン
        self.login_button = tk.Button(self, text='ログイン', command=self.login_click)
        self.login_button.place(x=180, y=80)

        # 登録ボタン（登録画面に遷移）
        self.register_button = tk.Button(self, text='登録', command=self.register_user)
        self.register_button.place(x=180, y=120)

    def login_click(self):
        email = self.id_entry.get()
        pw = self.pw_entry.get()
        account = login(email, pw)

        if account is None:
            self.label = tk.Label(self, text='ログイン失敗', bg='red')
            self.label.place(x=160, y=140)
        else:
            self.destroy()
            Menu(self.master, account)

    def register_user(self):
        # 登録画面に遷移
        self.destroy()
        RegisterUser(self.master)

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()
