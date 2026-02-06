import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import os

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        
        master.geometry('600x600')
        master.title('画像ビューア')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.button = tk.Button(self, text='ファイルを開く', command=self.button_click)
        self.button.pack(pady=10)

        self.image_label = tk.Label(self)
        self.image_label.pack()
        
    def button_click(self):
        file_types = [
            ('画像ファイル', '*.jpg;*.png;*.gif'),
            ('JPEGファイル', '*.jpg'),
            ('PNGファイル', '*.png'),
            ('GIFファイル', '*.gif')
        ]

        initial_dir = os.path.expanduser('~/Downloads')

        file_name = filedialog.askopenfilename(
            title='画像を選択してください',
            filetypes=file_types,
            initialdir=initial_dir
        )
        
        # 画像が選択された場合
        if file_name:
                img = Image.open(file_name)
                img = img.resize((500, 500), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                self.image_label.config(image=photo)
                self.image_label.image = photo        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()
