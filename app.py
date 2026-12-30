import tkinter as tk, os, datetime
root=tk.Tk(); root.attributes('-fullscreen',True); root.configure(bg='#1a2a4a'); root.title('Bilal Mac Shell')
bar=tk.Frame(root,bg='#111',height=32); bar.pack(fill='x')
tk.Label(bar,text='  Bilal   File   Edit   View   Go   Window',fg='white',bg='#111',font=('Segoe UI',11)).pack(side='left')
clock=tk.Label(bar,fg='white',bg='#111',font=('Segoe UI',11)); clock.pack(side='right')
def tick(): clock.config(text=datetime.datetime.now().strftime('%a %d %b  %I:%M %p  ')); root.after(1000,tick)
tick()
status=tk.Label(root,text='Bilal Mac Shell',fg='white',bg='#1a2a4a',font=('Segoe UI',36,'bold')); status.pack(pady=120)
tk.Label(root,text='Windows 10 - Esc dabao band karne ke liye',fg='#cdd6f4',bg='#1a2a4a',font=('Segoe UI',14)).pack()
def open_app(name,path):
    status.config(text=name)
    try: os.startfile(path)
    except Exception as e: status.config(text=name+' nahi khula')
dock=tk.Frame(root,bg='#222'); dock.pack(side='bottom',pady=24)
for name,path in [('Explorer','explorer.exe'),('Notepad','notepad.exe'),('Calc','calc.exe'),('Paint','mspaint.exe'),('Chrome','chrome.exe')]:
    tk.Button(dock,text=name,command=lambda n=name,p=path:open_app(n,p),width=10,height=3,font=('Segoe UI',11)).pack(side='left',padx=6,pady=6)
root.bind('<Escape>',lambda e:root.destroy())
root.mainloop()
