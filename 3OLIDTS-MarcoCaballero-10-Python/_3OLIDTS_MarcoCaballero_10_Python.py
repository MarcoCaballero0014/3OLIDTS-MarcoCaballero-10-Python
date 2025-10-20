# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, messagebox
from types import NoneType
import mysql.connector

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = ""
DATABASE = "prueba"

root = None
entryBusqueda = None
treeRegistros = None

def conectar ():
    return mysql.connector.connect (
        host = HOST,
        port = PORT,
        user = USER, 
        password = PASSWORD,
        database = DATABASE
        )

def getinfo ():
    sql = """
        SELECT Id, Nombre, Apellidos, Telefono, Estatura, Edad, Genero
        FROM info
        ORDER BY Id DESC;
    """
    cnx = None
    cur = None
    resultados = []
    try:
        cnx = conectar ()
        cur = cnx.cursor (dictionary = True)
        cur.execute(sql)
        for fila in cur:
            resultados.append(fila)
    except mysql.connector.Error as err:
        messagebox.showerror("Error de Base de Datos", f"Error al obtener info: {err}")
    finally: 
        if cur: 
            try: cur.close()
            except Exception : pass
        if cnx:
            try: cnx.close()
            except Exception: pass 
        return resultados

def buscarUsuarios (filtro):
    sql = """
        SELECT Id, Nombre, Apellidos, Telefono, Estatura, Edad, Genero
        FROM info WHERE Nombre LIKE %s OR Apellidos LIKE %s OR Telefono LIKE %s
        ORDER BY Id DESC;
        """
    valor_a_buscar = f"%{filtro}%"
    cnx = None
    cur = None
    resultados = []
    try:
        cnx = conectar()
        cur = cnx.cursor(dictionary = True)
        cur.execute (sql, (valor_a_buscar, valor_a_buscar, valor_a_buscar))
        for fila in cur: 
            resultados.append(fila)
    except mysql.connector.Error as err:
        messagebox.showerror("Error de Base de Datos", f"Error en la busqueda: {err}")
    finally: 
        if cur:
            try: cur.close()
            except Exception: pass
        if cnx: 
            try: cnx.close()
            except Exception: pass
    return resultados

def limpiarTreeview (tree):
    for item in tree.get_children():
        tree.delete(item)

def llenarTreeview (tree, filas):
    limpiarTreeview(tree)
    for fila in filas: 
        valores = (
                fila.get("Id", ""),
                fila.get("Nombre", ""),
                fila.get("Apellidos", ""),
                fila.get("Telefono", ""),
                fila.get("Estatura", ""),
                fila.get("Edad", ""),
                fila.get("Genero", "")
            )
        tree.insert("", tk.END, values = valores)

def configurarTreeview(tree):
    columnas = ["Id", "Nombre", "Apellidos", "Telefono", "Estatura", "Edad", "Genero"]
    tree["columns"] = columnas
    tree["show"] = "headings"
    for col in columnas:
        tree.heading(col, text=col)
        tree.column(col, width = 120, anchor =tk.W)
    tree.column("Id", width = 60, anchor = tk.CENTER)
    tree["selectmode"] = "browse"

def btnBuscarClick():
    filtro = entryBusqueda.get().strip()
    try:
        if not filtro:
            resultados = getinfo()
        else: 
            resultados = buscarUsuarios(filtro)
        llenarTreeview(treeRegistros, resultados)
        if len(resultados) == 0:
            messagebox.showinfo("Sin resultados", "No se encontraron registros con ese criterio.")
    except Exception as ex: 
        messagebox.showerror ("Error", f"Error en la busqueda: {ex}")

def cargarinfo():
    try: 
        lista = getinfo()
        llenarTreeview(treeRegistros, lista)
    except Exception as ex:
        messagebox.showerror("Error", f"Error al cargar los registros: {ex}")

def main ():
    global root, entryBusqueda, treeRegistros

    root = tk.Tk()
    root.title("Actividad 10 - DataGrid")
    root.geometry("900x520")
    root.resizable(True, True)

    
    frmTop = ttk.Frame(root)
    frmTop.pack(side=tk.TOP, fill = tk.X, padx = 10, pady = 10)

    ttk.Label(frmTop, text="Busqueda (nombre, apellidos o telefono):").pack(side=tk.LEFT)
    entryBusqueda = ttk.Entry(frmTop, width=40)
    entryBusqueda.pack(side=tk.LEFT, padx = 8)

    entryBuscar = ttk.Button(frmTop, text="Buscar", command = btnBuscarClick)
    entryBuscar.pack(side = tk.LEFT, padx=5)

    btnVerTodos = ttk.Button(frmTop, text = "Ver Todos",
                             command = cargarinfo)
    btnVerTodos.pack(side = tk.LEFT)


    frmGrid = ttk.Frame (root)
    frmGrid.pack(side = tk.TOP, fill = tk.BOTH, expand = True, padx = 10, pady = (0, 10))

    treeRegistros = ttk.Treeview(frmGrid)
    treeRegistros.pack(side = tk.LEFT, fill = tk.BOTH, expand = True)

    vsb = ttk.Scrollbar(frmGrid, orient = "vertical", command = treeRegistros.yview)
    hsb = ttk.Scrollbar(frmGrid, orient = "horizontal", command = treeRegistros.xview)

    treeRegistros.configure(yscrollcommand =vsb.set, xscrollcommand = hsb.set)
    vsb.pack(side = tk.RIGHT, fill = tk.Y)
    hsb.pack(side=tk.BOTTOM, fill = tk.X)

    configurarTreeview(treeRegistros) 

    cargarinfo() 

    root.mainloop()

if __name__ == "__main__":
    main()