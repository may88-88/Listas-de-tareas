import tkinter as tk

ventana = tk.Tk()
ventana.title("Mis Tareas")

# entrada (ARRIBA)
entrada = tk.Entry(ventana, width=40)
entrada.pack()

# lista (DEBAJO)
lista = tk.Listbox(ventana, width=40, height=10)
lista.pack()

def agregar(event=None):
    tarea = entrada.get()
    if tarea != "":
        lista.insert(tk.END, tarea)
        entrada.delete(0, tk.END)

def completar():
    try:
        seleccion = lista.curselection()
        tarea = lista.get(seleccion)
        lista.delete(seleccion)
        lista.insert(seleccion, "✓ " + tarea)
    except:
        print("No seleccionaste nada")

def eliminar():
    try:
        seleccion = lista.curselection()
        lista.delete(seleccion)
    except:
        print("No seleccionaste nada")

# botones
tk.Button(ventana, text="Añadir", command=agregar).pack()
tk.Button(ventana, text="Completar", command=completar).pack()
tk.Button(ventana, text="Eliminar", command=eliminar).pack()

# evento enter
entrada.bind("<Return>", agregar)

ventana.mainloop()