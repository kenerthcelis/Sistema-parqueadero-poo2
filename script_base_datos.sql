-- Script de creacion de base de datos para el Sistema de Gestion de Parqueadero (POO)
CREATE TABLE IF NOT EXISTS registros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT NOT NULL,
    tipo TEXT NOT NULL,
    hora_ingreso TEXT NOT NULL,
    hora_salida TEXT,
    valor_pagado REAL,
    estado TEXT NOT NULL
);
