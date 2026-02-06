import tkinter as tk
from tkinter import messagebox
from pygame import mixer
import os

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        self.master = master
        master.geometry('400x400')
        master.title('hello tkinter')
        
        # ウィンドウが閉じられるときのコールバック
        master.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        self.create_widgets()
        
    def create_widgets(self):
        self.button = tk.Button(self, text='bgm止める', command=self.button_click)
        self.button.pack()
        
        self.attack_button = tk.Button(self, text='攻撃', command=self.attack)
        self.attack_button.pack()
        
        self.jump_button = tk.Button(self, text='ジャンプ', command=self.jump)
        self.jump_button.pack()
        
        try:
            mixer.init()
            
            # ファイルパスを相対パスで指定
            base_path = os.path.dirname(os.path.abspath(__file__))
            bgm_path = os.path.join(base_path, "maou_bgm_fantasy08.mp3")
            attack_path = os.path.join(base_path, "maou_se_battle_gun03.mp3")
            jump_path = os.path.join(base_path, "maou_se_8bit08.mp3")
            
            # ファイルの存在確認
            if not os.path.exists(bgm_path):
                messagebox.showerror('エラー', f'BGMファイルが見つかりません: {bgm_path}')
                return
            if not os.path.exists(attack_path):
                messagebox.showerror('エラー', f'攻撃SEファイルが見つかりません: {attack_path}')
                return
            if not os.path.exists(jump_path):
                messagebox.showerror('エラー', f'ジャンプSEファイルが見つかりません: {jump_path}')
                return
            
            mixer.music.load(bgm_path)
            self.attack_se = mixer.Sound(attack_path)
            self.jump_se = mixer.Sound(jump_path)
            mixer.music.play(-1)
            
        except Exception as e:
            messagebox.showerror('エラー', f'音声の読み込みに失敗しました: {str(e)}')
        
    def button_click(self):
        mixer.music.stop()
        
    def attack(self):
        self.attack_se.play()
        
    def jump(self):
        self.jump_se.play()
    
    def on_closing(self):
        mixer.music.stop()
        mixer.quit()
        self.master.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()