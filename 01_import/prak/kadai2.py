import tkinter as tk

if __name__ == '__main__':
    root = tk.Tk()
    root.title("初めてのGUIアプリ")
    root.geometry("1200x600")
    root.resizable(False, False)

    label = tk.Label(root, text="１つ目のラベル")
    label.pack()
    label = tk.Label(root, text="2つ目のラベル")
    label.pack()
    label = tk.Label(root, text="3つ目のラベル")
    label.pack()
    button = tk.Button(root, text= "1つ目のボタン")
    button.pack()
    
    
    root.mainloop()