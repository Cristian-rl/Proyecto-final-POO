"""
PorteroBasico: Implementación concreta que tira al azar
Demuestra HERENCIA y POLIMORFISMO
"""
import random
from typing import Tuple, List
from model.portero import Portero #revisar si dejo
from model.tiro import Tiro

class PorteroBasico(Portero):
    """Portero de nivel básico que se tira aleatoriamente"""
    
    def __init__(self, nombre: str = "Portero Novato"):
        super().__init__(nombre, "basico")
        self.__direcciones = ['izquierda', 'centro', 'derecha']
        self.__alturas = ['arriba', 'medio', 'abajo']
    
    def predecir_tiro(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Implementación POLIMÓRFICA del método abstracto
        Este portero simplemente elige al azar
        
        Args:
            historial: NO lo usa, pero debe recibirlo por el contrato
            
        Returns:
            Tuple[str, str]: dirección y altura aleatoria
        """
        direccion = random.choice(self.__direcciones)
        altura = random.choice(self.__alturas)
        
        return direccion, altura
    
    def __repr__(self) -> str:
        return f"PorteroBasico(nombre='{self._nombre}')"