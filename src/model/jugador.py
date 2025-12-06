"""
Clase Jugador: Representa al jugador con sus estadísticas
"""
from typing import List, Dict
from model.tiro import Tiro

class Jugador:
    """Representa al jugador que ejecuta los penales"""
    
    def __init__(self, nombre: str):
        """
        Constructor del jugador
        
        Args:
            nombre: nombre del jugador
        """
        self.__nombre = nombre
        self.__goles = 0
        self.__fallos = 0
        self.__historial_tiros: List[Tiro] = []
    
    # Getters
    @property
    def nombre(self) -> str:
        return self.__nombre
    
    @property
    def goles(self) -> int:
        return self.__goles
    
    @property
    def fallos(self) -> int:
        return self.__fallos
    
    @property
    def historial_tiros(self) -> List[Tiro]:
        return self.__historial_tiros.copy()  # Devuelve copia para proteger el original
    
    def tirar_penal(self, direccion: str, altura: str, potencia: int) -> Tiro:
        """
        Ejecuta un tiro de penal
        
        Args:
            direccion: 'izquierda', 'centro', 'derecha'
            altura: 'arriba', 'medio', 'abajo'
            potencia: valor entre 1-100
            
        Returns:
            Tiro: el objeto tiro creado
        """
        tiro = Tiro(direccion, altura, potencia)
        self.__historial_tiros.append(tiro)
        return tiro
    
    def registrar_gol(self):
        """Incrementa el contador de goles"""
        self.__goles += 1
    
    def registrar_fallo(self):
        """Incrementa el contador de fallos"""
        self.__fallos += 1
    
    def obtener_estadisticas(self) -> Dict:
        """
        Retorna un diccionario con las estadísticas del jugador
        
        Returns:
            Dict con todas las estadísticas
        """
        total_tiros = self.__goles + self.__fallos
        porcentaje = (self.__goles / total_tiros * 100) if total_tiros > 0 else 0
        
        # Análisis por zonas
        zonas = {}
        for tiro in self.__historial_tiros:
            zona = tiro.obtener_zona()
            if zona not in zonas:
                zonas[zona] = {'total': 0, 'goles': 0}
            zonas[zona]['total'] += 1
            if tiro.fue_gol:
                zonas[zona]['goles'] += 1
        
        return {
            'nombre': self.__nombre,
            'goles': self.__goles,
            'fallos': self.__fallos,
            'total_tiros': total_tiros,
            'porcentaje_acierto': round(porcentaje, 2),
            'zonas': zonas
        }
    
    def reiniciar_estadisticas(self):
        """Reinicia todas las estadísticas del jugador"""
        self.__goles = 0
        self.__fallos = 0
        self.__historial_tiros.clear()
    
    def __str__(self) -> str:
        stats = self.obtener_estadisticas()
        return f"{self.__nombre} - Goles: {self.__goles} | Fallos: {self.__fallos} | Efectividad: {stats['porcentaje_acierto']}%"
    
    def __repr__(self) -> str:
        return f"Jugador(nombre='{self.__nombre}', goles={self.__goles}, fallos={self.__fallos})"