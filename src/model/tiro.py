"""
Clase Tiro: Representa un tiro al arco con sus características
"""
from datetime import datetime

class Tiro:
    """Representa un tiro de penal con todos sus atributos"""
    
    def __init__(self, direccion: str, altura: str, potencia: int):
        """
        Constructor del tiro
        
        Args:
            direccion: 'izquierda', 'centro', 'derecha'
            altura: 'arriba', 'medio', 'abajo'
            potencia: valor entre 1-100
        """
        self.__direccion = direccion
        self.__altura = altura
        self.__potencia = potencia
        self.__timestamp = datetime.now()
        self.__fue_gol = False
    
    # Getters (Encapsulamiento)
    @property
    def direccion(self) -> str:
        return self.__direccion
    
    @property
    def altura(self) -> str:
        return self.__altura
    
    @property
    def potencia(self) -> int:
        return self.__potencia
    
    @property
    def timestamp(self) -> datetime:
        return self.__timestamp
    
    @property
    def fue_gol(self) -> bool:
        return self.__fue_gol
    
    # Setter para marcar si fue gol
    @fue_gol.setter
    def fue_gol(self, valor: bool):
        self.__fue_gol = valor
    
    def obtener_zona(self) -> str:
        """Devuelve la zona completa del tiro (ej: 'izquierda_arriba')"""
        return f"{self.__direccion}_{self.__altura}"
    
    def __str__(self) -> str:
        resultado = "GOL" if self.__fue_gol else "ATAJADO"
        return f"Tiro: {self.obtener_zona()} | Potencia: {self.__potencia} | {resultado}"
    
    def __repr__(self) -> str:
        return f"Tiro(direccion='{self.__direccion}', altura='{self.__altura}', potencia={self.__potencia})"