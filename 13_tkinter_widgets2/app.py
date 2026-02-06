import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):        
        
        self.check_status_ip = tk.BooleanVar()
        self.check_status_fe = tk.BooleanVar()
        
        self.checkbox_ip = tk.Checkbutton(self, text='ITパスポート', variable=self.check_status_ip)
        self.checkbox_fe = tk.Checkbutton(self, text='基本情報処理試験', variable=self.check_status_fe)
        
        self.checkbox_ip.pack()
        self.checkbox_fe.pack()
        self.check_status_fe.set(True)
        
        self.button = tk.Button(self, text='Click', command=self.button_click)
        self.button.pack()
        
        self.radio_status = tk.IntVar()
        self.radio1 = tk.Radiobutton(self, text='1年生', variable=self.radio_status, value=1, command=self.button_click)
        self.radio2 = tk.Radiobutton(self, text='2年生', variable=self.radio_status, value=2, command=self.button_click)
        self.radio3 = tk.Radiobutton(self, text='3年生', variable=self.radio_status, value=3, command=self.button_click)
        self.radio1.pack(side='left')
        self.radio2.pack(side='left')
        self.radio3.pack(side='left')
        
        list = ['りんご', 'いちご', 'もも', 'すいか']
        self.combo = ttk.Combobox(self, values=list, state='readonly')
        self.combo.pack()
        self.combo.current(0)
        
        cimg1 = Image.open("C:/Users/Koshi/Pictures/アイコン/IMG_0351.JPEG")
        self.img1 = ImageTk.PhotoImage(cimg1)
        self.label1 = tk.Label(self, image=self.img1)
        self.label1.pack()
        
    def button_click(self):
        if self.check_status_ip.get():
                print('ITパスポートを持っています。')
        if self.check_status_fe.get():
                print('基本情報を持っています')
        if self.radio_status.get() == 1:
                print('1年生')
        if self.radio_status.get() == 2:
                print('2年生')
        if self.radio_status.get() == 3:
                print('3年生')
        
                
        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()