# Sistema de Gestión de Parqueadero (POO)

Aplicación de escritorio desarrollada en **Python** aplicando los pilares de la Programación Orientada a Objetos, manejo de excepciones personalizadas y persistencia de datos en **SQLite**.

## Estructura del Proyecto
- `modelo/`: Clases base y derivadas (`vehiculo`, `carro`, `moto`).
- `interfaces/`: Contrato de operaciones (`GestionParqueadero`).
- `excepciones/`: Excepciones personalizadas (`ParqueaderoLlenoError`, `vehiculoNoEncontradoError`, `PlacaInvalidaError`).
- `dao/`: Acceso a datos y operaciones CRUD en SQLite (`ParqueaderoDAO`).
- `vista/`: Interfaz gráfica construida con Tkinter (`AppParqueadero`).
- `main.py`: Punto de entrada de la aplicación.

## Instrucciones de Ejecución
1. Asegúrese de tener instalado **Python 3.10+**.
2. Ejecute en la terminal:
   ```bash
   python3 main.py
   ```
