import tkinter as tk
import random 

def button_click():
    num = random.randrange(0, 4) # 0以上4未満 0~3
    fortune = ['大吉', '中吉', '凶', '大凶']
    print(fortune[num])

if __name__ == '__main__':
    root = tk.Tk() # Tkクラスのインスタンスを生成

    root.geometry('400x300')
    root.title('Hello Tkinter')
    root.resizable(False, True)
    
    label = tk.Label(root, text='はじめてのtkinter')
    label.pack()
    button = tk.Button(root, text='押してね！'
                       , command=lambda:button_click())
    button.pack()


    root.mainloop() # ウィンドウを表示し続ける無限ループ