"""
PorteroIntermedio: Implementación que analiza patrones recientes
Demuestra HERENCIA y POLIMORFISMO con lógica más compleja
"""
import random
from typing import Tuple, List
from collections import Counter
from model.portero import Portero
from model.tiro import Tiro

class PorteroIntermedio(Portero):
    """Portero de nivel intermedio que analiza los últimos tiros"""
    
    def __init__(self, nombre: str = "Portero Experimentado"):
        super().__init__(nombre, "intermedio")
        self.__direcciones = ['izquierda', 'centro', 'derecha']
        self.__alturas = ['arriba', 'medio', 'abajo']
        self.__tiros_a_analizar = 5  # Analiza los últimos 5 tiros
    
    def predecir_tiro(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Implementación POLIMÓRFICA del método abstracto
        Este portero analiza los últimos N tiros y predice la zona más frecuente
        
        Args:
            historial: lista de tiros previos del jugador
            
        Returns:
            Tuple[str, str]: dirección y altura predicha
        """
        # Si no hay suficiente historial, tira al azar
        if len(historial) < 3:
            return random.choice(self.__direcciones), random.choice(self.__alturas)
        
        # Tomar los últimos N tiros
        tiros_recientes = historial[-self.__tiros_a_analizar:]
        
        # Contar direcciones y alturas más frecuentes
        direcciones_counter = Counter(t.direccion for t in tiros_recientes)
        alturas_counter = Counter(t.altura for t in tiros_recientes)
        
        # Obtener la más frecuente
        direccion_mas_comun = direcciones_counter.most_common(1)[0][0]
        altura_mas_comun = alturas_counter.most_common(1)[0][0]
        
        # 70% de probabilidad de ir a la zona más común, 30% sorpresa
        if random.random() < 0.7:
            return direccion_mas_comun, altura_mas_comun
        else:
            return random.choice(self.__direcciones), random.choice(self.__alturas)
    
    def __repr__(self) -> str:
        return f"PorteroIntermedio(nombre='{self._nombre}')"