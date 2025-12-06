"""
Clase abstracta Portero: Define el contrato para todos los porteros
Demuestra ABSTRACCIÓN y base para HERENCIA
"""
from abc import ABC, abstractmethod
from typing import Tuple, List
from model.tiro import Tiro

class Portero(ABC):
    """Clase abstracta que define el comportamiento base de un portero"""
    
    def __init__(self, nombre: str, nivel: str):
        """
        Constructor base del portero
        
        Args:
            nombre: nombre del portero
            nivel: 'basico', 'intermedio', 'avanzado'
        """
        self._nombre = nombre
        self._nivel = nivel
        self._atajadas = 0
        self._goles_recibidos = 0
    
    # Getters
    @property
    def nombre(self) -> str:
        return self._nombre
    
    @property
    def nivel(self) -> str:
        return self._nivel
    
    @property
    def atajadas(self) -> int:
        return self._atajadas
    
    @property
    def goles_recibidos(self) -> int:
        return self._goles_recibidos
    
    @abstractmethod
    def predecir_tiro(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Método abstracto que cada portero implementa diferente
        Este es el corazón del POLIMORFISMO
        
        Args:
            historial: lista de tiros previos del jugador
            
        Returns:
            Tuple[str, str]: (direccion, altura) donde el portero se tirará
        """
        pass
    
    def atajar(self, tiro: Tiro, historial: List[Tiro]) -> bool:
        """
        Intenta atajar un tiro
        
        Args:
            tiro: el tiro ejecutado por el jugador
            historial: historial de tiros previos
            
        Returns:
            bool: True si atajó, False si fue gol
        """
        # El portero predice dónde tirará (POLIMORFISMO - cada clase lo hace diferente)
        prediccion_dir, prediccion_alt = self.predecir_tiro(historial)
        
        # Si el portero adivinó la dirección y altura exacta, ataja
        if tiro.direccion == prediccion_dir and tiro.altura == prediccion_alt:
            # Con potencia muy alta (>80) puede ser gol igual
            if tiro.potencia > 80:
                atajo = False  # Gol por potencia
            else:
                atajo = True  # Atajó
        elif tiro.direccion == prediccion_dir:
            # Si adivinó solo la dirección, tiene chance según la potencia
            atajo = tiro.potencia < 70
        else:
            # No adivinó nada, es gol
            atajo = False
        
        # Actualizar estadísticas
        if atajo:
            self._atajadas += 1
        else:
            self._goles_recibidos += 1
        
        return atajo
    
    def obtener_estadisticas(self) -> dict:
        """Retorna las estadísticas del portero"""
        total = self._atajadas + self._goles_recibidos
        porcentaje = (self._atajadas / total * 100) if total > 0 else 0
        
        return {
            'nombre': self._nombre,
            'nivel': self._nivel,
            'atajadas': self._atajadas,
            'goles_recibidos': self._goles_recibidos,
            'porcentaje_atajadas': round(porcentaje, 2)
        }
    
    def reiniciar_estadisticas(self):
        """Reinicia las estadísticas del portero"""
        self._atajadas = 0
        self._goles_recibidos = 0
    
    def __str__(self) -> str:
        stats = self.obtener_estadisticas()
        return f"{self._nombre} ({self._nivel}) - Atajadas: {self._atajadas} | Goles: {self._goles_recibidos} | Efectividad: {stats['porcentaje_atajadas']}%"