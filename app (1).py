import sqlite3
import tkinter as tk
from tkinter import ttk

# Conexión a la base de datos
conn = sqlite3.connect("talleres.db")
cursor = conn.cursor()

# Función de búsqueda
def buscar():
    termino = entrada.get()
    cursor.execute("SELECT * FROM talleres WHERE servicio LIKE ? OR nombre LIKE ?", 
                   ('%' + termino + '%', '%' + termino + '%'))
    resultados = cursor.fetchall()
    lista.delete(*lista.get_children())
    for fila in resultados:
        lista.insert("", "end", values=fila)

# Función para limpiar el texto de sugerencia al hacer clic
def limpiar_texto(event):
    if entrada.get() == texto_sugerencia:
        entrada.delete(0, tk.END)
        entrada.config(fg="black")

# Función para restaurar el texto si se deja vacío
def restaurar_texto(event):
    if entrada.get() == "":
        entrada.insert(0, texto_sugerencia)
        entrada.config(fg="gray")

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("🔧 Buscador de Talleres")
ventana.geometry("1200x400")
ventana.configure(bg="#075692")

# Etiqueta de título
titulo = tk.Label(ventana, text="Buscador de Talleres", font=("Sans Seriff", 16, "bold"), bg="#f0f4f7", fg="#333")
titulo.pack(pady=10)

# Entrada con texto sugerido
texto_sugerencia = "Ingrese tipo de servicio: motor, frenos, luces"
entrada = tk.Entry(ventana, width=50, font=("Times New Roman", 12))
entrada.insert(0, texto_sugerencia)
entrada.config(fg="gray")
entrada.bind("<FocusIn>", limpiar_texto)
entrada.bind("<FocusOut>", restaurar_texto)
entrada.pack(pady=10)

# Botón de búsqueda
boton = tk.Button(ventana, text="Buscar", command=buscar, bg="#414546", fg="white", font=("Helvetica", 12), padx=10, pady=5)
boton.pack()

# Tabla de resultados
estilo = ttk.Style()
estilo.configure("Treeview", font=("Arial", 10), rowheight=25)
estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"))

lista = ttk.Treeview(ventana, columns=("ID", "Nombre", "Servicio", "Dirección", "Teléfono"), show="headings")
lista.heading("ID", text="ID")
lista.heading("Nombre", text="Nombre del Taller")
lista.heading("Servicio", text="Tipo de Servicio")
lista.heading("Dirección", text="Dirección")
lista.heading("Teléfono", text="Teléfono")
lista.pack(pady=15, fill="x", padx=20)

ventana.mainloop()
