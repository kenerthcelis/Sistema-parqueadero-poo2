from abc import ABC, abstractmethod
from modelo.vehiculos import vehiculo

class GestionParqueadero(ABC):
    @abstractmethod
    def registrar_ingreso(self, item: vehiculo):
        pass
        
    @abstractmethod
    def registrar_salida(self, placa: str) ->float:
        pass

    @abstractmethod
    def listar_activos(self) ->list:
        pass
