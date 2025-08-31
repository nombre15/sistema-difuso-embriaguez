import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import tkinter as tk
from tkinter import ttk, messagebox
 
bebidas_dict = {
    "Cerveza": {
        "Prima sin alcohol": 0.5,
        "Cola & pola limonada de coco": 2,
        "Andina refajo": 2.1,
        "RIO Light": 3,
        "RIO": 3,
        "Aguila Light": 3.39,
        "Andina Light": 3.4,
        "Michelob ultra": 3.5,
        "Costeña bacana": 3.7,
        "Pilsen": 4,
        "Bahia": 4.1,
        "Azteca": 4.2,
        "Central": 4.3,
        "Estrella": 4.6,
        "Vedett Extra Blanco": 4.7,
        "Bitburger": 4.8,
        "JP Chenet Fizzy Blanc Frizzante": 4.9,
        "Heineken": 5,
        "BBC Miel de abejas": 5.3,
        "Mojigata": 5.4,
        "Vedett Extra Ipa": 5.5,
        "3 cordilleras negra": 6.4,
        "86": 6.5,
        "Innis & Gunn": 6.6,
        "La Th1rt3en": 6.7,
        "Jack Daniels Cola": 7,
        "Steam Brew dorada": 7.8,
        "Steam Brew roja": 7.9,
        "4s": 8,
        "86": 8.6,
        "Cuba libre": 9,
        "Gulden Draak classic": 10.5,
        "Hollandia": 12,
    },
    "Tequila": {
        "Olmeca": 35,
        "Casa dragones": 37,
        "Don Nacho": 38,
    },
    "Whisky": {
        "Fireball": 33,
        "Jack Daniels Honey": 35,
        "Jack Daniels": 40,
    },
    "Vodka": {
        "Smirnoff Lulo": 25,
        "Absolut Vodka": 40,
        "Wheatley Vodka": 41,
    },
    "Ron": {
        "The Genuine Curacao": 25,
        "Blue Curacao": 26,
        "Ron viejo de caldas": 29,
        "Ron viejo de caldas": 35,
        "Brugal Siglo de oro": 40,
    },
    "Ginebra": {
        "Gordons": 37.5,
        "Selva": 40,
        "Hendricks": 41.4,
    },
    "Crema": {
        "Savors": 14,
        "Baileys": 17,
    },
    "Herbal": {
        "Riga Black": 30,
        "Jagermeister": 35,
    },
    "Mezcal": {
        "Axanath": 48,
    }
}

cerveza = ctrl.Antecedent(np.arange(0, 13.1, 0.1), 'cerveza')
tequila = ctrl.Antecedent(np.arange(0, 50, 0.5), 'tequila')
whisky = ctrl.Antecedent(np.arange(0, 69, 0.5), 'whisky')
vodka = ctrl.Antecedent(np.arange(0, 96, 0.5), 'vodka')
ron =  ctrl.Antecedent(np.arange(0, 85, 0.5), 'ron')
ginebra =  ctrl.Antecedent(np.arange(0, 96, 0.1), 'ginebra')
crema = ctrl.Antecedent(np.arange(0, 25, 0.5), 'crema')
herbal = ctrl.Antecedent(np.arange(0, 55, 0.5), 'herbal')
mezcal = ctrl.Antecedent(np.arange(0, 60, 0.5), 'mezcal')
embriaguez = ctrl.Consequent(np.arange(0, 101, 1), 'embriaguez')
 
cerveza['bajo']=fuzz.trimf(cerveza.universe,[0,2,4])
cerveza['medio']=fuzz.trimf(cerveza.universe,[3.5,5.5,7.5])
cerveza['alto']=fuzz.trimf(cerveza.universe,[7,10,13])
 
tequila['bajo']=fuzz.trimf(tequila.universe,[0,19,38])
tequila['medio']=fuzz.trimf(tequila.universe,[37.5,40.25,43])
tequila['alto']=fuzz.trimf(tequila.universe,[42.5,45.75,49])
 
whisky['bajo']=fuzz.trimf(whisky.universe,[0,19,38])
whisky['medio']=fuzz.trimf(whisky.universe,[37.5,39.25,41])
whisky['alto']=fuzz.trimf(whisky.universe,[40.5,54.25,68])
 
vodka['bajo']=fuzz.trimf(vodka.universe,[0,20,40])
vodka['medio']=fuzz.trimf(vodka.universe,[39.5,49.75,60])
vodka['alto']=fuzz.trimf(vodka.universe,[58,76.5,95])
 
ron['bajo']=fuzz.trimf(ron.universe,[0,19,38])
ron['medio']=fuzz.trimf(ron.universe,[37.5,39.75,42])
ron['alto']=fuzz.trimf(ron.universe,[41,62.5,84])
 
ginebra['bajo']=fuzz.trimf(ginebra.universe,[0,19,38])
ginebra['medio']=fuzz.trimf(ginebra.universe,[36.5,43.25,50])
ginebra['alto']=fuzz.trimf(ginebra.universe,[46.5,70.75,95])
 
crema['bajo']=fuzz.trimf(crema.universe,[0,7.5,15])
crema['medio']=fuzz.trimf(crema.universe,[14.5,17.25,20])
crema['alto']=fuzz.trimf(crema.universe,[18,21,24])
 
herbal['bajo']=fuzz.trimf(herbal.universe,[0,13,26])
herbal['medio']=fuzz.trimf(herbal.universe,[25,30,35])
herbal['alto']=fuzz.trimf(herbal.universe,[34,44,54])
 
mezcal['bajo']=fuzz.trimf(mezcal.universe,[0,20.5,41])
mezcal['medio']=fuzz.trimf(mezcal.universe,[39,43.5,48])
mezcal['alto']=fuzz.trimf(mezcal.universe,[47.5,50.75,54])
 
embriaguez['bajo'] = fuzz.trimf(embriaguez.universe, [0, 20, 40])
embriaguez['medio'] = fuzz.trimf(embriaguez.universe, [25, 47.5, 70])
embriaguez['alto'] = fuzz.trimf(embriaguez.universe, [60, 80, 100])

#VODKA COMBINACIONES
rule1 = ctrl.Rule(vodka['bajo'] | vodka['medio'], embriaguez['medio'])
rule2 = ctrl.Rule(vodka['alto'], embriaguez['alto'])
rule3 = ctrl.Rule(vodka['bajo'] & (tequila['bajo'] | tequila['medio'] | tequila['alto'] | mezcal['bajo'] | mezcal['medio'] | mezcal['alto'] | whisky['bajo'] | whisky['medio'] | whisky['alto'] | ginebra['bajo'] | ginebra['medio'] | cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | ron['bajo'] | ron['medio'] | herbal['bajo'] | herbal['medio'] | herbal['alto'] | crema['bajo'] | crema['medio'] | crema['alto']), embriaguez['medio'])
rule4 = ctrl.Rule(vodka['medio'] & (tequila['medio'] | tequila['alto'] | mezcal['bajo'] | mezcal['medio'] | mezcal['alto'] | ginebra['bajo'] |  ginebra['medio'] | herbal['medio'] | herbal['alto'] | ron['bajo'] | ron['medio'] | whisky['medio'] | whisky['bajo']), embriaguez['alto'])
rule5 = ctrl.Rule(vodka['medio'] & (cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['bajo'] | crema['bajo'] | crema['medio'] | crema['alto']), embriaguez['medio'])
rule6 = ctrl.Rule((vodka['medio'] | vodka['bajo']) & (ron['alto'] | ginebra['alto']|  whisky['alto']), embriaguez['alto'])

#TEQUILA COMBINACIONES
rule7 = ctrl.Rule(tequila['bajo'], embriaguez['bajo'])
rule8 = ctrl.Rule(tequila['medio'] | tequila['alto'], embriaguez['medio'])
rule9 = ctrl.Rule(tequila['alto'] & (crema['bajo'] | crema['medio'] | crema['alto'] | mezcal['bajo'] | mezcal['medio'] | herbal['medio'] | herbal['bajo'] | ron['bajo'] | ron['medio'] | whisky['bajo'] | whisky['medio'] | ginebra['bajo'] | ginebra['medio'] | cerveza['medio'] | cerveza['alto']), embriaguez['medio'])
rule10 = ctrl.Rule(tequila['alto'] & (herbal['alto'] | whisky['alto'] | mezcal['alto']), embriaguez['alto'])
rule11 = ctrl.Rule((tequila['bajo'] | tequila['medio']) & (mezcal['bajo'] | mezcal['medio'] | mezcal['alto'] | herbal['alto'] | herbal['medio'] | herbal['bajo'] | ginebra['bajo'] | ginebra['medio'] | cerveza['medio'] | cerveza['alto'] | ron['bajo'] | ron['medio'] | whisky['bajo'] | whisky['medio'] | whisky['alto'] | crema['bajo'] | crema['medio'] | crema['alto']), embriaguez['medio'])
rule12 = ctrl.Rule((tequila['bajo'] | tequila['medio'] | tequila['alto']) & cerveza['bajo'], embriaguez['bajo'])
rule13 = ctrl.Rule((tequila['bajo'] | tequila['medio'] | tequila['alto']) & (ginebra['alto'] | ron['alto']), embriaguez['alto'])

#MEZCAL COMBINACIONES
rule14 = ctrl.Rule((mezcal['bajo'] | mezcal['medio'] | mezcal['alto']), embriaguez['medio'])
rule15 = ctrl.Rule(mezcal['alto'] & (crema['bajo'] | crema['medio'] | crema['alto'] | herbal['medio'] | herbal['bajo'] | ginebra['bajo'] | ron['bajo'] | ron['medio'] | whisky['bajo'] | whisky['medio']), embriaguez['medio'])
rule16 = ctrl.Rule(mezcal['alto'] & (herbal['alto'] | ginebra['medio']), embriaguez['alto'])
rule17 = ctrl.Rule((mezcal['bajo'] | mezcal['medio']) & (crema['bajo'] | crema['medio'] | crema['alto'] | herbal['alto'] | herbal['medio'] | herbal['bajo'] | ginebra['bajo'] | ginebra['medio'] | ron['bajo'] | ron['medio'] | whisky['bajo'] | whisky['medio']), embriaguez['medio'])
rule18 = ctrl.Rule((mezcal['bajo'] | mezcal['medio'] | mezcal['alto']) & (ginebra['alto'] | ron['alto'] | whisky['alto']), embriaguez['alto'])
rule19 = ctrl.Rule((mezcal['bajo'] | mezcal['medio'] | mezcal['alto']) & (cerveza['bajo'] | cerveza['medio'] | cerveza['alto']), embriaguez['medio'])

#GINEBRA
rule20 = ctrl.Rule(ginebra['bajo'] , embriaguez['bajo'])
rule21 = ctrl.Rule(ginebra['medio'] , embriaguez['medio'])
rule22 = ctrl.Rule(ginebra['alto'], embriaguez['alto'])
rule23 = ctrl.Rule(ginebra['bajo'] & (crema['bajo'] | crema['medio'] | crema['alto'] | cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['medio'] | herbal['bajo'] | whisky['bajo'] | ron['bajo']), embriaguez['bajo'])
rule24 = ctrl.Rule(ginebra['bajo'] & (herbal['alto'] | whisky['medio'] | ron['medio']), embriaguez['medio'])
rule25 = ctrl.Rule(ginebra['medio'] & (crema['bajo'] | crema['medio'] | crema['alto'] | cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['bajo']), embriaguez['medio'])
rule26 = ctrl.Rule(ginebra['medio'] & (herbal['medio'] | herbal['alto'] | ron['bajo'] | ron['medio'] | whisky['medio']  | whisky['bajo']), embriaguez['alto'])
rule27 = ctrl.Rule((ginebra['bajo'] | ginebra['medio']) & (ron['alto'] | whisky['alto']), embriaguez['alto'])

#WHISKY
rule28 = ctrl.Rule(whisky['bajo'] , embriaguez['bajo'])
rule29 = ctrl.Rule(whisky['medio'] , embriaguez['medio'])
rule30 = ctrl.Rule(whisky['alto'], embriaguez['alto'])
rule31 = ctrl.Rule(whisky['bajo'] & (herbal['alto'] | crema['medio'] | crema['alto'] | herbal['medio'] | ron['bajo']) , embriaguez['medio'])
rule32 = ctrl.Rule(whisky['bajo'] & (crema['bajo'] | cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['bajo']), embriaguez['bajo'])
rule33 = ctrl.Rule(whisky['medio'] & (herbal['medio'] | herbal['bajo'] | ron['bajo']), embriaguez['medio'])
rule34 = ctrl.Rule(whisky['alto'] & (herbal['bajo'] | herbal['medio'] | ron['bajo'] | ron['medio']), embriaguez['medio'])
rule35 = ctrl.Rule((whisky['bajo'] | whisky['medio']) & ron['medio'], embriaguez['medio'])
rule36 = ctrl.Rule((whisky['medio'] | whisky['alto']) & herbal['alto'], embriaguez['alto'])
rule37 = ctrl.Rule((whisky['bajo'] | whisky['medio'] | whisky['alto']) & ron['alto'], embriaguez['alto'])
rule38 = ctrl.Rule((whisky['medio'] | whisky['alto']) & (cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | crema['bajo'] | crema['medio'] | crema['alto']), embriaguez['medio'])

#RON
rule39 = ctrl.Rule(ron['bajo'] , embriaguez['bajo'])
rule40 = ctrl.Rule(ron['medio'] , embriaguez['medio'])
rule41 = ctrl.Rule(ron['alto'], embriaguez['alto'])
rule42 = ctrl.Rule(ron['bajo'] & (crema['bajo'] | cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['bajo']), embriaguez['bajo'])
rule43 = ctrl.Rule(ron['bajo'] & (herbal['alto'] | crema['medio'] | crema['alto'] | herbal['medio']) , embriaguez['medio'])
rule44 = ctrl.Rule(ron['medio'] & (herbal['medio'] | herbal['bajo'] | crema['alto']), embriaguez['medio'])
rule45 = ctrl.Rule(ron['alto'] & (herbal['medio'] | herbal['bajo'] | crema['alto']), embriaguez['alto'])
rule46 = ctrl.Rule((ron['medio'] | ron['alto']) & (cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | crema['bajo'] | crema['medio']), embriaguez['medio'])
rule47 = ctrl.Rule((ron['medio'] | ron['alto']) & herbal['alto'], embriaguez['alto'])

#CREMA
rule48 = ctrl.Rule(crema['bajo'] | crema['medio'] | crema['alto'], embriaguez['bajo'])
rule49 = ctrl.Rule(crema['bajo'] & herbal['alto'], embriaguez['medio'])
rule50 = ctrl.Rule((crema['bajo'] | crema['medio'] | crema['alto']) & (cerveza['bajo'] | cerveza['medio'] | cerveza['alto'] | herbal['bajo']), embriaguez['bajo'])
rule51 = ctrl.Rule((crema['bajo'] | crema['medio'] | crema['alto']) & herbal['medio'], embriaguez['medio'])
rule52 = ctrl.Rule((crema['medio'] | crema['alto']) & herbal['alto'], embriaguez['alto'])

#HERBAL
rule53 = ctrl.Rule(herbal['bajo'] | herbal['medio'], embriaguez['bajo'])
rule54 = ctrl.Rule(herbal['alto'], embriaguez['medio'])
rule55 = ctrl.Rule((herbal['bajo'] | herbal['medio'] | herbal['alto']) & (cerveza['bajo'] | cerveza['medio']), embriaguez['bajo'])
rule56 = ctrl.Rule((herbal['bajo'] | herbal['medio']) & cerveza['alto'], embriaguez['bajo'])
rule57 = ctrl.Rule(herbal['alto'] & cerveza['alto'], embriaguez['medio'])

#CERVEZA
rule58 = ctrl.Rule(cerveza['bajo'] | cerveza['medio'] | cerveza['alto'], embriaguez['bajo'])

embriaguez_ctrl = ctrl.ControlSystem([
  rule1, rule2, rule3, rule4, rule5, rule6,
  rule7, rule8, rule9, rule10, rule11, rule12,
  rule13, rule14, rule15, rule16, rule17, rule18,
  rule19, rule20, rule21, rule22, rule23, rule24,
  rule25, rule26, rule27, rule28, rule29, rule30,
  rule31, rule32, rule33, rule34, rule35, rule36,
  rule37, rule38, rule39, rule40, rule41, rule42,
  rule43, rule44, rule45, rule46, rule47, rule48,
  rule49, rule50, rule51, rule52, rule53, rule54,
  rule55, rule56, rule57, rule58
])

embriaguez_sim = ctrl.ControlSystemSimulation(embriaguez_ctrl)

#FUNCIONES
def actualizar_bebidas(event, combo_tipo, combo_bebida):
    tipo = combo_tipo.get()
    if tipo in bebidas_dict:
        opciones = [f"{bebida} ({porc}%)" for bebida, porc in bebidas_dict[tipo].items()]
        combo_bebida["values"] = opciones
    else:
        combo_bebida["values"] = []

    combo_bebida.set("")

def actualizar_opciones(event=None):
    tipos = list(bebidas_dict.keys())

    tipo1 = combo_tipo1.get()
    tipo2 = combo_tipo2.get()

    if tipo2:
        valores1 = [t for t in tipos if t != tipo2]
    else:
        valores1 = tipos
    combo_tipo1["values"] = valores1
    if tipo1 not in valores1:
        combo_tipo1.set("")

    if tipo1:
        valores2 = [t for t in tipos if t != tipo1]
    else:
        valores2 = tipos
    combo_tipo2["values"] = valores2
    if tipo2 not in valores2:
        combo_tipo2.set("")


def get_abv(tipo, bebida_con_abv):
    if not tipo or not bebida_con_abv:
        return 0.0
    
    bebida = bebida_con_abv.split(" (")[0]
    if tipo in bebidas_dict and bebida in bebidas_dict[tipo]:
        return float(bebidas_dict[tipo][bebida])
    return 0.0

def mostrar_resultado(nivel, valor):

    result_win = tk.Toplevel(root)
    result_win.title("Resultado de la simulación")
    result_win.geometry("350x260")
    result_win.configure(bg="#3B4252")

    if nivel == "bajo":
        emoji = "🟢"
        color = "#A3BE8C"
    elif nivel == "medio":
        emoji = "🟡"
        color = "#EBCB8B"
    else:
        emoji = "🔴"
        color = "#BF616A"

    tk.Label(result_win, text="Nivel de embriaguez",
             font=("Segoe UI", 14, "bold"), fg="white", bg="#3B4252").pack(pady=(15, 5))

    tk.Label(result_win, text=f"{emoji} {nivel.capitalize()}",
             font=("Segoe UI", 18, "bold"), fg=color, bg="#3B4252").pack(pady=10)

    tk.Label(result_win, text=f"Valor difuso: {valor:.2f}",
             font=("Segoe UI", 12), fg="#D8DEE9", bg="#3B4252").pack(pady=5)

    ttk.Button(result_win, text="Cerrar", command=result_win.destroy).pack(pady=15)

def calcular():
    try:
        tipo1, bebida1 = combo_tipo1.get(), combo_bebida1.get()
        tipo2, bebida2 = combo_tipo2.get(), combo_bebida2.get()

        # 🔹 Validación de formulario vacío
        if not tipo1 or not bebida1 or not tipo2 or not bebida2:
            messagebox.showerror("Error", "Por favor llene el formulario")
            return

        embriaguez_sim.reset()

        antecedentes = ["cerveza", "tequila", "whisky", "vodka", "ron", "ginebra", "crema", "herbal", "mezcal"]
        for a in antecedentes:
            embriaguez_sim.input[a] = 0.0

        if tipo1 and tipo2 and tipo1 == tipo2:
            valor_comb = get_abv(tipo1, bebida1) + get_abv(tipo2, bebida2)
            embriaguez_sim.input[tipo1.lower()] = valor_comb
        else:
            if tipo1:
                embriaguez_sim.input[tipo1.lower()] = get_abv(tipo1, bebida1)
            if tipo2:
                embriaguez_sim.input[tipo2.lower()] = get_abv(tipo2, bebida2)

        embriaguez_sim.compute()
        resultado = embriaguez_sim.output['embriaguez']

        niveles = embriaguez.terms.keys()
        max_label = max(
            niveles,
            key=lambda lbl: fuzz.interp_membership(
                embriaguez.universe, embriaguez[lbl].mf, resultado
            )
        )

        mostrar_resultado(max_label, resultado)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def on_tipo1_selected(event):

    actualizar_bebidas(event, combo_tipo1, combo_bebida1)
    actualizar_opciones(event)

def on_tipo2_selected(event):

    actualizar_bebidas(event, combo_tipo2, combo_bebida2)
    actualizar_opciones(event)

# INTERFAZ MEJORADA
root = tk.Tk()
root.title("🍸 Simulador de Embriaguez Difusa 🍹")
root.geometry("750x280")
root.configure(bg="#2E3440") 

style = ttk.Style()
style.theme_use("clam")

# Estilo para Combobox
style.configure("TCombobox",
                fieldbackground="#3B4252",
                background="#4C566A",
                foreground="white",
                borderwidth=1,
                relief="flat",
                padding=5)
style.map("TCombobox",
          fieldbackground=[("readonly", "#3B4252")],
          foreground=[("readonly", "white")])

# Estilo para Botón
style.configure("TButton",
                background="#88C0D0",
                foreground="black",
                font=("Segoe UI", 11, "bold"),
                padding=8,
                relief="flat")
style.map("TButton",
          background=[("active", "#81A1C1")])

# Frame principal
frame = tk.Frame(root, bg="#2E3440")
frame.pack(expand=True, padx=20, pady=20)

# Título
title = tk.Label(frame, text="Simulador de Embriaguez Difusa",
                 font=("Segoe UI", 16, "bold"), fg="#ECEFF4", bg="#2E3440")
title.grid(row=0, column=0, columnspan=4, pady=(0, 15))

# BEBIDA 1
tk.Label(frame, text="Tipo 1:", font=("Segoe UI", 11), bg="#2E3440", fg="white").grid(row=1, column=0, padx=5, pady=5, sticky="e")
combo_tipo1 = ttk.Combobox(frame, values=list(bebidas_dict.keys()), state="readonly", width=25)
combo_tipo1.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Bebida 1:", font=("Segoe UI", 11), bg="#2E3440", fg="white").grid(row=1, column=2, padx=5, pady=5, sticky="e")
combo_bebida1 = ttk.Combobox(frame, state="readonly", width=40)
combo_bebida1.grid(row=1, column=3, padx=5, pady=5)
combo_tipo1.bind("<<ComboboxSelected>>", on_tipo1_selected)

# BEBIDA 2
tk.Label(frame, text="Tipo 2:", font=("Segoe UI", 11), bg="#2E3440", fg="white").grid(row=2, column=0, padx=5, pady=5, sticky="e")
combo_tipo2 = ttk.Combobox(frame, values=list(bebidas_dict.keys()), state="readonly", width=25)
combo_tipo2.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame, text="Bebida 2:", font=("Segoe UI", 11), bg="#2E3440", fg="white").grid(row=2, column=2, padx=5, pady=5, sticky="e")
combo_bebida2 = ttk.Combobox(frame, state="readonly", width=40)
combo_bebida2.grid(row=2, column=3, padx=5, pady=5)
combo_tipo2.bind("<<ComboboxSelected>>", on_tipo2_selected)

# BOTÓN
btn = ttk.Button(frame, text="Calcular 🍷", command=calcular, style="TButton")
btn.grid(row=3, column=0, columnspan=4, pady=15)

root.mainloop()