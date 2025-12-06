"""
EstadisticasController: Maneja estadísticas avanzadas y análisis
"""
import numpy as np
from typing import Dict, List, Tuple
from collections import Counter

class EstadisticasController:
    """Controlador para generar estadísticas y análisis avanzados"""
    
    @staticmethod
    def calcular_efectividad_por_zona(historial_tiros) -> Dict:
        """
        Calcula la efectividad del jugador por zona
        
        Args:
            historial_tiros: lista de objetos Tiro
            
        Returns:
            Dict con efectividad por zona
        """
        if not historial_tiros:
            return {}
        
        zonas_stats = {}
        
        for tiro in historial_tiros:
            zona = tiro.obtener_zona()
            
            if zona not in zonas_stats:
                zonas_stats[zona] = {
                    'intentos': 0,
                    'goles': 0,
                    'efectividad': 0.0,
                    'potencia_promedio': 0.0,
                    'potencias': []
                }
            
            zonas_stats[zona]['intentos'] += 1
            zonas_stats[zona]['potencias'].append(tiro.potencia)
            
            if tiro.fue_gol:
                zonas_stats[zona]['goles'] += 1
        
        # Calcular efectividad y potencia promedio
        for zona, stats in zonas_stats.items():
            if stats['intentos'] > 0:
                stats['efectividad'] = (stats['goles'] / stats['intentos']) * 100
                stats['potencia_promedio'] = sum(stats['potencias']) / len(stats['potencias'])
            
            # Limpiar lista de potencias (no necesaria en el output)
            del stats['potencias']
        
        return zonas_stats
    
    @staticmethod
    def obtener_zona_mas_efectiva(historial_tiros) -> Tuple[str, float]:
        """
        Obtiene la zona donde el jugador es más efectivo
        
        Args:
            historial_tiros: lista de objetos Tiro
            
        Returns:
            Tuple[str, float]: (zona, efectividad)
        """
        zonas = EstadisticasController.calcular_efectividad_por_zona(historial_tiros)
        
        if not zonas:
            return "N/A", 0.0
        
        zona_mejor = max(zonas.items(), key=lambda x: x[1]['efectividad'])
        return zona_mejor[0], zona_mejor[1]['efectividad']
    
    @staticmethod
    def obtener_tendencias(historial_tiros, ventana: int = 5) -> Dict:
        """
        Analiza tendencias recientes del jugador
        
        Args:
            historial_tiros: lista de objetos Tiro
            ventana: número de tiros recientes a analizar
            
        Returns:
            Dict con análisis de tendencias
        """
        if len(historial_tiros) < ventana:
            return {
                'direccion_favorita': None,
                'altura_favorita': None,
                'patron_detectado': False,
                'racha_goles': 0
            }
        
        tiros_recientes = historial_tiros[-ventana:]
        
        # Contar direcciones y alturas
        direcciones = [t.direccion for t in tiros_recientes]
        alturas = [t.altura for t in tiros_recientes]
        
        dir_counter = Counter(direcciones)
        alt_counter = Counter(alturas)
        
        # Detectar racha de goles
        racha = 0
        for tiro in reversed(historial_tiros):
            if tiro.fue_gol:
                racha += 1
            else:
                break
        
        # Detectar patrones (ej: alterna entre izquierda y derecha)
        patron = EstadisticasController.__detectar_patron_simple(direcciones)
        
        return {
            'direccion_favorita': dir_counter.most_common(1)[0][0],
            'altura_favorita': alt_counter.most_common(1)[0][0],
            'patron_detectado': patron,
            'racha_goles': racha,
            'variedad': len(set(t.obtener_zona() for t in tiros_recientes))
        }
    
    @staticmethod
    def __detectar_patron_simple(secuencia: List[str]) -> bool:
        """
        Detecta si hay un patrón simple en la secuencia
        
        Args:
            secuencia: lista de direcciones
            
        Returns:
            bool: True si detecta patrón
        """
        if len(secuencia) < 3:
            return False
        
        # Patrón alternante
        for i in range(len(secuencia) - 2):
            if secuencia[i] == secuencia[i+2] and secuencia[i] != secuencia[i+1]:
                return True
        
        # Patrón repetitivo (mismo lugar 3+ veces seguidas)
        contador = 1
        for i in range(1, len(secuencia)):
            if secuencia[i] == secuencia[i-1]:
                contador += 1
                if contador >= 3:
                    return True
            else:
                contador = 1
        
        return False
    
    @staticmethod
    def generar_heatmap_data(historial_tiros) -> Dict:
        """
        Genera datos para un heatmap de zonas
        
        Args:
            historial_tiros: lista de objetos Tiro
            
        Returns:
            Dict con matriz de calor 3x3
        """
        # Matriz 3x3 (direccion x altura)
        direcciones = ['izquierda', 'centro', 'derecha']
        alturas = ['arriba', 'medio', 'abajo']
        
        # Inicializar matriz
        heatmap = np.zeros((3, 3))
        
        for tiro in historial_tiros:
            dir_idx = direcciones.index(tiro.direccion)
            alt_idx = alturas.index(tiro.altura)
            heatmap[alt_idx][dir_idx] += 1
        
        return {
            'matriz': heatmap.tolist(),
            'direcciones': direcciones,
            'alturas': alturas,
            'total_tiros': len(historial_tiros)
        }
    
    @staticmethod
    def calcular_estadisticas_potencia(historial_tiros) -> Dict:
        """
        Analiza estadísticas de potencia
        
        Args:
            historial_tiros: lista de objetos Tiro
            
        Returns:
            Dict con stats de potencia
        """
        if not historial_tiros:
            return {
                'promedio': 0,
                'maxima': 0,
                'minima': 0,
                'desviacion': 0
            }
        
        potencias = [t.potencia for t in historial_tiros]
        
        return {
            'promedio': round(np.mean(potencias), 2),
            'maxima': max(potencias),
            'minima': min(potencias),
            'desviacion': round(np.std(potencias), 2)
        }
    
    @staticmethod
    def comparar_efectividad_vs_portero(historial_tiros, nivel_portero: str) -> Dict:
        """
        Compara la efectividad contra diferentes niveles de portero
        
        Args:
            historial_tiros: lista de objetos Tiro
            nivel_portero: nivel actual del portero
            
        Returns:
            Dict con análisis comparativo
        """
        if not historial_tiros:
            return {}
        
        goles = sum(1 for t in historial_tiros if t.fue_gol)
        total = len(historial_tiros)
        efectividad = (goles / total * 100) if total > 0 else 0
        
        # Recomendación según efectividad
        if efectividad >= 80:
            recomendacion = "¡Excelente! Intenta subir de nivel"
        elif efectividad >= 60:
            recomendacion = "Buen desempeño, sigue practicando"
        elif efectividad >= 40:
            recomendacion = "Necesitas más práctica en este nivel"
        else:
            recomendacion = "Considera bajar de nivel temporalmente"
        
        return {
            'nivel_actual': nivel_portero,
            'efectividad': round(efectividad, 2),
            'goles': goles,
            'intentos': total,
            'recomendacion': recomendacion
        }
    
    @staticmethod
    def generar_reporte_completo(jugador, portero, historial_tiros) -> Dict:
        """
        Genera un reporte completo de estadísticas
        
        Args:
            jugador: objeto Jugador
            portero: objeto Portero
            historial_tiros: lista de objetos Tiro
            
        Returns:
            Dict con reporte completo
        """
        return {
            'jugador': jugador.obtener_estadisticas(),
            'portero': portero.obtener_estadisticas(),
            'zonas': EstadisticasController.calcular_efectividad_por_zona(historial_tiros),
            'mejor_zona': EstadisticasController.obtener_zona_mas_efectiva(historial_tiros),
            'tendencias': EstadisticasController.obtener_tendencias(historial_tiros),
            'potencia': EstadisticasController.calcular_estadisticas_potencia(historial_tiros),
            'heatmap': EstadisticasController.generar_heatmap_data(historial_tiros),
            'comparativa': EstadisticasController.comparar_efectividad_vs_portero(
                historial_tiros, portero.nivel
            )
        }