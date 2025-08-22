import tkinter as tk
from tkinter import ttk
#import requests as req
#import json
#import os
import database as db

db.start()

teams = []

def pokedex():
	dex = tk.Toplevel(root)
	dex.title('Pokedex')
	pokebild = tk.PhotoImage(file=f'pictures/0.png').zoom(8,8)
	lbpoke = tk.Label(dex)
	lbpoke['image'] = pokebild
	lbpoke.pack(padx=10, pady=5)
	comb = ttk.Combobox(dex,values=['1','2','5'])
	comb.set('Wert bitte eingeben')
	comb.pack()
	
def team_neu():
    global tm
    tm = tk.Toplevel(root)
    tm.title('Neues Team')
    anzeigen = []
    for i in range(6):
        ttk.Label(tm,text=f'Pokemon {i+1}:').grid(row=i,column=0)
        lb = ttk.Label(tm,width=10)
        lb.grid(row=i,column=1)
        anzeigen.append(lb)
        ttk.Button(tm,text='Aendern',command=lambda:change_poke(i)).grid(row=i,column=2)
        
def change_poke(num):
    sel = tk.Toplevel(tm)
    sel.title('Pokemon auswählen')
    comb_gen = ttk.Combobox(sel,values=['Alle Gen',*[f'Gen {i+1}' for i in range(9)]])
    comb_gen.grid(row=0,column=0,pady=10)
    comb_poke = ttk.Combobox(sel,values=[db.get_poke_name(i).title() for i in range(50)])
    accept_button = ttk.Button(sel,text='Fertig',command=lambda:helper_change_poke(num))
    accept_button.grid(row=2,column=0)
    comb_poke.grid(row=1,column=0)
    comb_gen.state(['readonly'])
    comb_poke.state(['readonly'])
    
def helper_change_poke(num):
    

root = tk.Tk()
root.title('Pokemon Battle Simulator')
ttk.Label(root, text="Pokemon Battle Simulator\nVersion: alpha3.0").pack()
mleiste = tk.Menu(root)
mteams = tk.Menu(mleiste)
mteams.add_command(label='Neu',command=team_neu)
mleiste.add_cascade(label='Teams',menu=mteams)
mleiste.add_command(label='Pokedex',command=pokedex)
root['menu'] = mleiste
container = ttk.Frame(root)
canvas = tk.Canvas(container)
scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)

scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

container.pack(fill="both", expand=True)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# --- Add many labels ---
for i in range(30):
    ttk.Label(scrollable_frame,text=db.get_poke_name(i).title()).pack(anchor="w", padx=10, pady=2)

root.mainloop()
