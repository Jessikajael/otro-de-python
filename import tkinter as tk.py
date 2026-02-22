import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # Cambia por tu usuario
        password="",        # Cambia por tu contraseña
        database="tu_base_de_datos" 
    )

def consultar_empleado():
    id_buscado = ent_id.get()
    try:
        conn = conectar()
        cursor = conn.cursor()
        
        if id_buscado:
            # Buscar un empleado específico por ID
            cursor.execute("SELECT * FROM Empleados WHERE IDEmpleado = %s", (id_buscado,))
            empleado = cursor.fetchone()
            if empleado:
                limpiar_campos()
                ent_nombre.insert(0, empleado[1])
                ent_apellido.insert(0, empleado[2])
                ent_fecha.insert(0, empleado[3])
                ent_sueldo.insert(0, empleado[4])
                ent_profesion.insert(0, empleado[5])
            else:
                messagebox.showinfo("Error", "ID no encontrado")
        else:
            # Desplegar todos si el campo ID está vacío
            cursor.execute("SELECT * FROM Empleados")
            todos = cursor.fetchall()
            mostrar_tabla(todos)
            
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Error de Base de Datos", f"{err}")

def limpiar_campos():
    ent_nombre.delete(0, tk.END)
    ent_apellido.delete(0, tk.END)
    ent_fecha.delete(0, tk.END)
    ent_sueldo.delete(0, tk.END)
    ent_profesion.delete(0, tk.END)

def mostrar_tabla(datos):
    # Ventana emergente con la lista completa
    top = tk.Toplevel()
    top.title("Lista de Empleados")
    tree = ttk.Treeview(top, columns=("ID", "Nombre", "Apellido", "Sueldo", "Profesion"), show='headings')
    for col in ("ID", "Nombre", "Apellido", "Sueldo", "Profesion"):
        tree.heading(col, text=col)
    for fila in datos:
        tree.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[4], fila[5]))
    tree.pack(padx=10, pady=10)

# Configuración de la Interfaz (GUI)
root = tk.Tk()
root.title("Gestión de Empleados")

# Etiquetas y Cuadros de texto
tk.Label(root, text="ID a Buscar:").grid(row=0, column=0)
ent_id = tk.Entry(root)
ent_id.grid(row=0, column=1)

tk.Label(root, text="Nombre:").grid(row=1, column=0)
ent_nombre = tk.Entry(root)
ent_nombre.grid(row=1, column=1)

tk.Label(root, text="Apellido:").grid(row=2, column=0)
ent_apellido = tk.Entry(root)
ent_apellido.grid(row=2, column=1)

tk.Label(root, text="Fecha Nac.:").grid(row=3, column=0)
ent_fecha = tk.Entry(root)
ent_fecha.grid(row=3, column=1)

tk.Label(root, text="Sueldo:").grid(row=4, column=0)
ent_sueldo = tk.Entry(root)
ent_sueldo.grid(row=4, column=1)

tk.Label(root, text="Profesión:").grid(row=5, column=0)
ent_profesion = tk.Entry(root)
ent_profesion.grid(row=5, column=1)

# Botón de acción
btn_consultar = tk.Button(root, text="Consultar / Listar Todos", command=consultar_empleado)
btn_consultar.grid(row=6, column=0, columnspan=2, pady=10)

root.mainloop()
