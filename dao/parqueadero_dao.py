import sqlite3
from datetime import datetime
from interfaces.gestion_interface import GestionParqueadero
from modelo.vehiculos import vehiculo, carro, moto
from excepciones.errores import ParqueaderoLlenoError, vehiculoNoEncontradoError

class ParqueaderoDAO(GestionParqueadero):
    CAPACIDAD_MAXIMA = 20

    def __init__(self, db_name="parqueadero.db"):
        self.db_name = db_name
        self._crear_tabla()

    def _conectar(self):
        return sqlite3.connect(self.db_name)

    def _crear_tabla(self):
        with self._conectar() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS registros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    placa TEXT NOT NULL,
                    tipo TEXT NOT NULL,
                    hora_ingreso TEXT NOT NULL,
                    hora_salida TEXT,
                    valor_pagado REAL,
                    estado TEXT NOT NULL
                )
            """)

    def registrar_ingreso(self, item: vehiculo):
        if len(self.listar_activos()) >= self.CAPACIDAD_MAXIMA:
            raise ParqueaderoLlenoError("El parqueadero está lleno (máximo 20 cupos).")
        
        tipo = "Carro" if isinstance(item, carro) else "Moto"
        with self._conectar() as conn:
            conn.execute(
                "INSERT INTO registros (placa, tipo, hora_ingreso, estado) VALUES (?, ?, ?, ?)",
                (item.placa, tipo, item.hora_ingreso.isoformat(), "ACTIVO")
            )

    def registrar_salida(self, placa: str) -> float:
        placa = placa.upper()
        with self._conectar() as conn:
            cursor = conn.execute(
                "SELECT id, tipo, hora_ingreso FROM registros WHERE placa = ? AND estado = 'ACTIVO'",
                (placa,)
            )
            fila = cursor.fetchone()
            if not fila:
                raise vehiculoNoEncontradoError(f"No se encontró un vehículo activo con placa {placa}.")

            id_reg, tipo, ingreso_str = fila
            hora_ingreso = datetime.fromisoformat(ingreso_str)
            hora_salida = datetime.now()
            minutos = int((hora_salida - hora_ingreso).total_seconds() // 60)

            obj_vehiculo = carro(placa, hora_ingreso) if tipo == "Carro" else moto(placa, hora_ingreso)
            total = obj_vehiculo.calcular_tarifa(minutos)

            conn.execute(
                "UPDATE registros SET hora_salida = ?, valor_pagado = ?, estado = 'FINALIZADO' WHERE id = ?",
                (hora_salida.isoformat(), total, id_reg)
            )
            return total

    def listar_activos(self) -> list:
        with self._conectar() as conn:
            cursor = conn.execute(
                "SELECT id, placa, tipo, hora_ingreso FROM registros WHERE estado = 'ACTIVO'"
            )
            return cursor.fetchall()

    def eliminar_registro(self, id_registro: int):
        with self._conectar() as conn:
            conn.execute("DELETE FROM registros WHERE id = ?", (id_registro,))
