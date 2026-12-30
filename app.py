import tkinter as tk, os, datetime
root=tk.Tk(); root.geometry('900x600'); root.title('Bilal Mac Shell')
bar=tk.Frame(root,bg='#222',height=30); bar.pack(fill='x')
tk.Label(bar,text='  Bilal   File   Edit   View',fg='white',bg='#222').pack(side='left')
clock=tk.Label(bar,fg='white',bg='#222'); clock.pack(side='right')
def tick(): clock.config(text=datetime.datetime.now().strftime('%a %I:%M %p  ')); root.after(1000,tick)
tick()
status=tk.Label(root,text='Bilal Mac Shell\nWindows 10',font=('Segoe UI',28)); status.pack(pady=80)
def open_app(name,path):
    status.config(text=name+' khul raha hai...')
    try: os.startfile(path)
    except Exception as e: status.config(text=name+' nahi khula: '+str(e))
dock=tk.Frame(root,bg='#333'); dock.pack(side='bottom',pady=20)
for name,path in [('Explorer','explorer.exe'),('Notepad','notepad.exe'),('Calc','calc.exe'),('Paint','mspaint.exe')]:
    tk.Button(dock,text=name,command=lambda n=name,p=path:open_app(n,p),width=12,height=2).pack(side='left',padx=8,pady=8)
root.mainloop()
