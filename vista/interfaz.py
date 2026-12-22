import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from dao.parqueadero_dao import ParqueaderoDAO
from modelo.vehiculos import carro, moto
from excepciones.errores import ParqueaderoLlenoError, vehiculoNoEncontradoError, PlacaInvalidaError


class AppParqueadero:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion de Parqueadero - POO")
        self.root.geometry("650x450")
        self.dao = ParqueaderoDAO()

        frame_top = tk.LabelFrame(root, text="Control de Vehículos", padx=10, pady=10)
        frame_top.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_top, text="Placa:").grid(row=0, column=0, padx=5)
        self.entry_placa = tk.Entry(frame_top, width=15)
        self.entry_placa.grid(row=0, column=1, padx=5)

        tk.Label(frame_top, text="Tipo:").grid(row=0, column=2, padx=5)
        self.combo_tipo = ttk.Combobox(frame_top, values=["Carro", "Moto"], state="readonly", width=12)
        self.combo_tipo.current(0)
        self.combo_tipo.grid(row=0, column=3, padx=5)

        tk.Button(frame_top, text="Registrar Ingreso", bg="#28a745", fg="white", command=self.ingresar).grid(row=0, column=4, padx=5)
        tk.Button(frame_top, text="Registrar Salida", bg="#dc3545", fg="white", command=self.salir).grid(row=0, column=5, padx=5)

        self.tabla = ttk.Treeview(root, columns=("ID", "Placa", "Tipo", "Ingreso"), show="headings")
        for col in ("ID", "Placa", "Tipo", "Ingreso"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=140)
        self.tabla.pack(fill="both", expand=True, padx=15, pady=5)

        tk.Button(root, text="Eliminar Registro Seleccionado", command=self.eliminar).pack(pady=10)
        self.actualizar_tabla()

    def ingresar(self):
        try:
            placa = self.entry_placa.get().strip()
            if len(placa) < 5:
                raise PlacaInvalidaError("Ingrese una placa válida (mínimo 5 caracteres).")
            
            tipo = self.combo_tipo.get()
            obj_vehiculo = carro(placa, datetime.now()) if tipo == "Carro" else moto(placa, datetime.now())
            self.dao.registrar_ingreso(obj_vehiculo)
            
            self.entry_placa.delete(0, tk.END)
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", f"{tipo} con placa {obj_vehiculo.placa} ingresado.")
        except (PlacaInvalidaError, ParqueaderoLlenoError) as e:
            messagebox.showwarning("Atención", str(e))

    def salir(self):
        try:
            placa = self.entry_placa.get().strip()
            if not placa:
                raise PlacaInvalidaError("Digite la placa para registrar la salida.")
            
            total = self.dao.registrar_salida(placa)
            self.entry_placa.delete(0, tk.END)
            self.actualizar_tabla()
            messagebox.showinfo("Cobro Generado", f"Salida exitosa.\nTotal a pagar: ${total:,.0f} COP")
        except (PlacaInvalidaError, vehiculoNoEncontradoError) as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione una fila de la tabla para eliminar.")
            return
        id_reg = self.tabla.item(seleccion[0])["values"][0]
        self.dao.eliminar_registro(id_reg)
        self.actualizar_tabla()
        messagebox.showinfo("Eliminado", "Registro eliminado de la base de datos.")

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        for fila in self.dao.listar_activos():
            self.tabla.insert("", tk.END, values=fila)