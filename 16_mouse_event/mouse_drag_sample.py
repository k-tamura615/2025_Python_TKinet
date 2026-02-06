import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master, height=200, width=300)
        self.pack()

        master.geometry("300x200")
        master.title("mouse_event Sample")

        self.create_widgets()

    def create_widgets(self):
        #Labelインスタンスの生成
        self.label = tk.Label(self,text="ドラッグで移動", relief="solid", borderwidth=1)
        self.label.place(x=10, y=20)
        self.label.bind("<B1-Motion>", self.move_event)
        self.label.bind("<Button-1>", self.get_now_pos)

    def get_now_pos(self, event):
        # 対象ウィジェットのplaceの設定値を取得
        self.place_info = event.widget.place_info()

        # 現在地のウィジェットの座標を取得
        self.x = int(self.place_info["x"])
        self.y = int(self.place_info["y"])

        # クリック時の座標の取得
        self.x_start = event.x_root
        self.y_start = event.y_root

    def move_event(self, event):
        # 新しい座標の再計算
        self.x = self.x + event.x_root - self.x_start
        self.y = self.y + event.y_root - self.y_start

        # 新しい座標の設定
        event.widget.place_configure(x=self.x)
        event.widget.place_configure(y=self.y)

        # ドラッグ後の座標の取得
        self.x_start = event.x_root
        self.y_start = event.y_root

if __name__ == "__main__":
    root = tk.Tk()
    Application(master=root)
    root.mainloop()