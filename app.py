import tkinter as tk, subprocess, datetime
root=tk.Tk(); root.attributes('-fullscreen',False); root.geometry('900x600'); root.title('Bilal Mac Shell')
bar=tk.Frame(root,bg='#222',height=30); bar.pack(fill='x')
tk.Label(bar,text='  Bilal   File   Edit   View',fg='white',bg='#222').pack(side='left')
clock=tk.Label(bar,fg='white',bg='#222'); clock.pack(side='right')
def tick(): clock.config(text=datetime.datetime.now().strftime('%a %I:%M %p  ')); root.after(1000,tick)
tick()
tk.Label(root,text='Bilal Mac Shell\nWindows 10',font=('Segoe UI',28)).pack(pady=80)
dock=tk.Frame(root,bg='#333'); dock.pack(side='bottom',pady=20)
for name,cmd in [('Explorer','explorer'),('Notepad','notepad'),('Calc','calc'),('Chrome','start chrome')]:
    tk.Button(dock,text=name,command=lambda c=cmd:subprocess.Popen(c,shell=True),width=12,height=2).pack(side='left',padx=8,pady=8)
root.mainloop()
