from abc import ABC, abstractmethod
from datetime import datetime

#1. ABSTRACCION: Plantilla base que no se puede instanciar directamente
class vehiculo(ABC):
    def __init__ (self, placa: str, hora_ingreso:datetime):
        self.__placa = placa.upper()
        self.__hora_ingreso= hora_ingreso

    @abstractmethod
    def calcular_tarifa(self,minutos: int) -> float:
        pass
    
    @property
    def placa(self):
        return self.__placa

    @property
    def hora_ingreso(self):
        return self.__hora_ingreso
        
class carro(vehiculo):
    TARIFA_MINUTO =100.0

    def calcular_tarifa(self, minutos:int) -> float:
        return max(minutos, 1) * self.TARIFA_MINUTO

class moto(vehiculo):
    TARIFA_MINUTO =50.0

    def calcular_tarifa_(self, minutos:int) -> float:
        return max(minutos, 1) * self. TARIFA_MINUTO
