import tkinter as tk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='あなたは何の資格をもっていますか？')
        self.label.pack()
        
        self.check_status_ip = tk.BooleanVar()
        self.check_status_fe = tk.BooleanVar()
        self.check_status_ap = tk.BooleanVar()
        self.check_status_sc = tk.BooleanVar()
        self.check_status_db = tk.BooleanVar()
        self.check_status_nw = tk.BooleanVar()
        
        self.checkbox_ip = tk.Checkbutton(self, text='ITパスポート', variable=self.check_status_ip)
        self.checkbox_fe = tk.Checkbutton(self, text='基本情報処理試験', variable=self.check_status_fe)
        self.checkbox_ap = tk.Checkbutton(self, text='応用情報技術者試験', variable=self.check_status_ap)
        self.checkbox_sc = tk.Checkbutton(self, text='情報処理安全確保支援士試験', variable=self.check_status_sc)
        self.checkbox_db = tk.Checkbutton(self, text='データベーススペシャリスト試験', variable=self.check_status_db)
        self.checkbox_nw = tk.Checkbutton(self, text='ネットワークスペシャリスト試験', variable=self.check_status_nw)
        
        self.checkbox_ip.pack(anchor='w')
        self.checkbox_fe.pack(anchor='w')
        self.checkbox_ap.pack(anchor='w')
        self.checkbox_sc.pack(anchor='w')
        self.checkbox_db.pack(anchor='w')
        self.checkbox_nw.pack(anchor='w')
        
        
        self.button = tk.Button(self, text='決定', command=self.button_click)
        self.button.pack()
        

    
    def button_click(self):
        if self.check_status_ip.get():
            print('ITパスポートを持っています。')
        if self.check_status_fe.get():
            print('基本情報を持っています')
        if self.check_status_ap.get():
            print('応用情報を持っています')
        if self.check_status_sc.get():
            print('情報処理安全確保支援士を持っています')
        if self.check_status_db.get():
            print('データベーススペシャリストを持っています')
        if self.check_status_nw.get():
            print('ネットワークスペシャリストをもっています。')
    
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()