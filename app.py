import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector





def obtener_conexion():
    try:
        return mysql.connector.connect(
            host="localhost",
            database="asistencia",
            user="root",
            password="1234",
            port=3306
        )
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo conectar a la base de datos:\n{e}")
        return None






class Alumno:
    def __init__(self, nombre, apellido, edad, telefono, email, genero):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.telefono = telefono
        self.email = email
        self.genero = genero

class Inscripcion:
    def __init__(self, alumno, deporte, categoria,hora_inscripcion, fecha_inscripcion):
        self.alumno = alumno
        self.deporte = deporte
        self.categoria = categoria
        self.hora = hora_inscripcion
        self.fecha_inscripcion = fecha_inscripcion






class Academia:
    def __init__(self):
        self.deportes = ["Fútbol", "Vóley", "Natación", "Futsal", "Baloncesto", "Balonmano", "Atletismo"]
        self.categorias = ["Niños (6-12 años)", "Niñas (6-12 años)", "Joven (13-18 años)", "Señoritas (13-18 años)", "Mayores(18-25 años)"]
        self.crear_tablas()

    def crear_tablas(self):
        conexion = obtener_conexion()
        if conexion:
            cursor = conexion.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS alumnos (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(50),
                    apellido VARCHAR(50),
                    edad INT,
                    telefono VARCHAR(20),
                    email VARCHAR(50),
                    genero VARCHAR(20)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS inscripciones (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    alumno_id INT,
                    deporte VARCHAR(50),
                    categoria VARCHAR(50),
                    fecha DATE,
                    FOREIGN KEY(alumno_id) REFERENCES alumnos(id)
                )
            """)
            conexion.commit()
            conexion.close()

    def inscribir_alumno(self, nombre, apellido, edad, telefono, email, genero, deporte, categoria):
        conexion = obtener_conexion()
        if conexion:
            cursor = conexion.cursor()

            cursor.execute(
                "INSERT INTO alumnos (nombre, apellido, edad, telefono, email, genero) VALUES (%s,%s,%s,%s,%s,%s)",
                (nombre, apellido, edad, telefono, email, genero)
            )
            alumno_id = cursor.lastrowid
            
            cursor.execute(
                "INSERT INTO inscripciones (alumno_id, deporte, categoria, fecha) VALUES (%s,%s,%s,%s)",
                (alumno_id, deporte, categoria, datetime.date.today())
            )
            conexion.commit()
            conexion.close()
            return f"Alumno {nombre} {apellido} inscrito en {deporte} ({categoria})"
        else:
            return "Error al conectar con la base de datos"
        

    def obtener_alumnos(self):
        conexion = obtener_conexion()
        if conexion:
            cursor = conexion.cursor()
            cursor.execute("SELECT nombre, apellido, edad, telefono, email, genero FROM alumnos")
            datos = cursor.fetchall()
            conexion.close()
            return datos
        return []

    def obtener_inscripciones(self):
        conexion = obtener_conexion()
        if conexion:
            cursor = conexion.cursor()
            cursor.execute("""
                SELECT a.nombre, a.apellido, i.deporte, i.categoria, i.fecha
                FROM inscripciones i
                JOIN alumnos a ON i.alumno_id = a.id
            """)
            datos = cursor.fetchall()
            conexion.close()
            return datos
        return []

def obtener_pagos(self):
        conexion = obtener_conexion()
        if conexion:
            cursor = conexion.cursor()
            cursor.execute("""
                SELECT a.nombre, a.apellido, i.deporte, i.categoria, i.fecha
                FROM inscripciones i
                JOIN alumnos a ON i.alumno_id = a.id
            """)
            datos = cursor.fetchall()
            conexion.close()
            return datos
        return []




academia = Academia()

def ventana_principal():
    root = tk.Tk()
    root.title("Academia Deportiva")
    root.geometry("900x600")


    
    
    
    try:
        imagen = Image.open("imagen.png").resize((900,600))
        fondo_img = ImageTk.PhotoImage(imagen)
        canvas = tk.Canvas(root, width=900, height=600)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=fondo_img, anchor="nw")
    except:
        canvas = tk.Canvas(root, width=900, height=600, bg="#4DBCE9")
        canvas.pack(fill="both", expand=True)




    ttk.Button(root, text="INSCRIBIR ALUMNO", command=lambda: crear_formulario_inscripcion(root)).place(x=350, y=200)
    ttk.Button(root, text="MOSTRAR ALUMNOS", command=lambda: mostrar_lista("alumnos")).place(x=350, y=260)
    ttk.Button(root, text="MOSTRAR INSCRIPCIONES", command=lambda: mostrar_lista("inscripciones")).place(x=330, y=320)
    ttk.Button(root, text="SALIR", style="VerdeBebe.TButton", command=root.destroy).place(x=370, y=380)
    root.mainloop()

def crear_formulario_inscripcion(root):
    form = tk.Toplevel(root)
    form.title("Inscripción de Alumno")
    form.geometry("600x750")

    labels = ["Nombre", "Apellido", "Edad", "Teléfono", "Email"]
    entries = {}

    for label in labels:
        tk.Label(form, text=label).pack()
        entry = tk.Entry(form)
        entry.pack()
        entries[label] = entry

    tk.Label(form, text="Género").pack()
    genero_var = tk.StringVar()
    ttk.Combobox(form, textvariable=genero_var, values=["Masculino", "Femenino"]).pack()

    tk.Label(form, text="Deporte").pack()
    deporte_var = tk.StringVar()
    ttk.Combobox(form, textvariable=deporte_var, values=academia.deportes).pack()

    tk.Label(form, text="Categoría").pack()
    categoria_var = tk.StringVar()
    ttk.Combobox(form, textvariable=categoria_var, values=academia.categorias).pack()

    def guardar():
        datos = {k: v.get() for k, v in entries.items()}
        resultado = academia.inscribir_alumno(
            datos["Nombre"], datos["Apellido"], datos["Edad"],
            datos["Teléfono"], datos["Email"],
            genero_var.get(), deporte_var.get(), categoria_var.get()
        )
        messagebox.showinfo("Éxito", resultado)
        form.destroy()

    ttk.Button(form, text="Guardar Inscripción", command=guardar).pack(pady=20)

def mostrar_lista(tipo):
    ventana = tk.Toplevel()
    ventana.title("Listado")
    ventana.geometry("800x600")

    texto = tk.Text(ventana, width=100, height=45)
    texto.pack()

    if tipo == "alumnos":
        alumnos = academia.obtener_alumnos()
        for a in alumnos:
            texto.insert(tk.END, f"{a[0]} {a[1]} - {a[2]} años - {a[5]}\n")
    else:
        inscripciones = academia.obtener_inscripciones()
        for i in inscripciones:
            texto.insert(tk.END, f"{i[0]} {i[1]} | {i[2]} | {i[3]} | {i[4]}\n")


if __name__ == "__main__":
    ventana_principal()

