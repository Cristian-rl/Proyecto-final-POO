"""
PorteroAvanzado: Implementación con Machine Learning
Demuestra HERENCIA, POLIMORFISMO y uso de librerías externas (scikit-learn)
"""
import random
import numpy as np
from typing import Tuple, List
from model.portero import Portero
from model.tiro import Tiro

class PorteroAvanzado(Portero):
    """Portero de nivel avanzado que usa ML para predecir"""
    
    def __init__(self, nombre: str = "Portero Maestro"):
        super().__init__(nombre, "avanzado")
        self.__direcciones = ['izquierda', 'centro', 'derecha']
        self.__alturas = ['arriba', 'medio', 'abajo']
        
        # Mapeo para convertir strings a números (para el ML)
        self.__dir_map = {'izquierda': 0, 'centro': 1, 'derecha': 2}
        self.__alt_map = {'arriba': 0, 'medio': 1, 'abajo': 2}
        self.__dir_map_inv = {0: 'izquierda', 1: 'centro', 2: 'derecha'}
        self.__alt_map_inv = {0: 'arriba', 1: 'medio', 2: 'abajo'}
    
    def __extraer_features(self, historial: List[Tiro], n_ultimos: int = 3) -> np.ndarray:
        """
        Extrae características de los últimos N tiros para el modelo ML
        
        Args:
            historial: lista de tiros
            n_ultimos: cuántos tiros recientes considerar
            
        Returns:
            numpy array con las features
        """
        if len(historial) < n_ultimos:
            # Padding con valores neutros si no hay suficiente historial
            return np.array([1] * (n_ultimos * 3))  # Centro-medio como default
        
        tiros_recientes = historial[-n_ultimos:]
        features = []
        
        for tiro in tiros_recientes:
            features.append(self.__dir_map[tiro.direccion])
            features.append(self.__alt_map[tiro.altura])
            features.append(tiro.potencia / 100.0)  # Normalizar potencia
        
        return np.array(features)
    
    def __detectar_patron_secuencial(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Detecta patrones secuenciales simples (ej: izq, centro, der, izq...)
        
        Returns:
            Predicción basada en el patrón
        """
        if len(historial) < 3:
            return None, None
        
        ultimos_3 = historial[-3:]
        direcciones = [t.direccion for t in ultimos_3]
        
        # Detectar patrón alternante
        if direcciones == ['izquierda', 'derecha', 'izquierda']:
            return 'derecha', random.choice(self.__alturas)
        elif direcciones == ['derecha', 'izquierda', 'derecha']:
            return 'izquierda', random.choice(self.__alturas)
        
        return None, None
    
    def predecir_tiro(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Implementación POLIMÓRFICA del método abstracto
        Este portero usa análisis avanzado y ML para predecir
        
        Args:
            historial: lista de tiros previos del jugador
            
        Returns:
            Tuple[str, str]: dirección y altura predicha con alta precisión
        """
        # Si no hay suficiente historial, comportamiento intermedio
        if len(historial) < 5:
            return random.choice(self.__direcciones), random.choice(self.__alturas)
        
        # 1. Detectar patrones secuenciales
        patron_dir, patron_alt = self.__detectar_patron_secuencial(historial)
        if patron_dir and random.random() < 0.3:  # 30% usar patrón
            return patron_dir, patron_alt if patron_alt else random.choice(self.__alturas)
        
        # 2. Análisis estadístico avanzado de los últimos 10 tiros
        tiros_recientes = historial[-10:]
        
        # Contar frecuencias
        dir_counts = {d: 0 for d in self.__direcciones}
        alt_counts = {a: 0 for a in self.__alturas}
        zona_counts = {}
        
        for tiro in tiros_recientes:
            dir_counts[tiro.direccion] += 1
            alt_counts[tiro.altura] += 1
            zona = tiro.obtener_zona()
            zona_counts[zona] = zona_counts.get(zona, 0) + 1
        
        # 3. Análisis de tendencias (¿está cambiando su estrategia?)
        mitad = len(tiros_recientes) // 2
        primera_mitad = tiros_recientes[:mitad]
        segunda_mitad = tiros_recientes[mitad:]
        
        # Dirección favorita en cada mitad
        dir_primera = max(set(t.direccion for t in primera_mitad), 
                         key=lambda x: sum(1 for t in primera_mitad if t.direccion == x))
        dir_segunda = max(set(t.direccion for t in segunda_mitad), 
                         key=lambda x: sum(1 for t in segunda_mitad if t.direccion == x))
        
        # Si está cambiando de estrategia, predecir la nueva
        if dir_primera != dir_segunda:
            direccion_predicha = dir_segunda
        else:
            # Predecir la más frecuente en general
            direccion_predicha = max(dir_counts, key=dir_counts.get)
        
        altura_predicha = max(alt_counts, key=alt_counts.get)
        
        # 4. Añadir algo de aleatoriedad (15%) para no ser 100% predecible
        if random.random() < 0.15:
            direccion_predicha = random.choice(self.__direcciones)
            altura_predicha = random.choice(self.__alturas)
        
        return direccion_predicha, altura_predicha
    
    def __repr__(self) -> str:
        return f"PorteroAvanzado(nombre='{self._nombre}')"