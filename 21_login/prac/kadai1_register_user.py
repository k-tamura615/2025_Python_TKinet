import tkinter as tk
from tkinter import messagebox
from kadai1_auth import insert_user

class RegisterUser(tk.Frame):
    def __init__(self, master):
        super().__init__(master, width=400, height=400)
        self.pack()

        master.geometry('400x400')
        master.title('ユーザー登録')

        self.create_widgets()

    def create_widgets(self):
        # 各項目のラベル
        self.id_label = tk.Label(self, text='ID:')
        self.id_label.place(x=120, y=20)
        self.pw_label = tk.Label(self, text='パスワード:')
        self.pw_label.place(x=120, y=50)
        self.name_label = tk.Label(self, text='名前:')
        self.name_label.place(x=120, y=80)
        self.role_label = tk.Label(self, text='権限:')
        self.role_label.place(x=120, y=110)

        # 各入力欄
        self.id_entry = tk.Entry(self)
        self.id_entry.place(x=160, y=20)
        self.pw_entry = tk.Entry(self, show='*')
        self.pw_entry.place(x=160, y=50)
        self.name_entry = tk.Entry(self)
        self.name_entry.place(x=160, y=80)

        # 権限の選択（ラジオボタン）
        self.role_var = tk.StringVar(value='1')  # デフォルトは生徒（'1'）
        self.role_teacher = tk.Radiobutton(self, text='教員', variable=self.role_var, value='0')
        self.role_teacher.place(x=160, y=110)
        self.role_student = tk.Radiobutton(self, text='生徒', variable=self.role_var, value='1')
        self.role_student.place(x=220, y=110)

        # 登録ボタン
        self.register_button = tk.Button(self, text='登録', command=self.register_user)
        self.register_button.place(x=180, y=140)

        # 戻るボタン
        self.return_button = tk.Button(self, text='戻る', command=self.return_event)
        self.return_button.place(x=160, y=170)

    def register_user(self):
        # 入力された情報を取得
        user_id = self.id_entry.get()
        password = self.pw_entry.get()
        name = self.name_entry.get()
        role = self.role_var.get()  # ラジオボタンの選択値（'0' or '1'）

        # ユーザーをDBに登録
        insert_user(name, user_id, password, role)

        # 登録成功のメッセージボックスを表示
        messagebox.showinfo("成功", "登録が成功しました。")

    def return_event(self):
        from login import Application
        self.destroy()
        Application(self.master)
