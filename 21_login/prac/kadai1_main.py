import tkinter as tk
from kadai1_register_user import RegisterUser

if __name__ == '__main__':
    root = tk.Tk()
    app = RegisterUser(master=root)  
    app.mainloop()
