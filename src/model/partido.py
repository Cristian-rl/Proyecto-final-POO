"""
Clase Partido: Orquesta el juego entre Jugador y Portero
Conecta todas las piezas del MODEL
"""
from typing import Dict, Tuple
from model.jugador import Jugador
from model.portero import Portero
from model.tiro import Tiro

class Partido:
    """Representa un partido de penales entre jugador y portero"""
    
    # Modos de juego disponibles
    MODO_PRACTICA = "practica"
    MODO_TORNEO = "torneo"
    MODO_SUPERVIVENCIA = "supervivencia"
    
    def __init__(self, jugador: Jugador, portero: Portero, modo: str = MODO_PRACTICA, penales_totales: int = 10):
        """
        Constructor del partido
        
        Args:
            jugador: instancia de Jugador
            portero: instancia de Portero (cualquier tipo por polimorfismo)
            modo: tipo de juego ('practica', 'torneo', 'supervivencia')
            penales_totales: número de penales (solo aplica en torneo)
        """
        self.__jugador = jugador
        self.__portero = portero
        self.__modo = modo
        self.__penales_totales = penales_totales
        self.__penales_jugados = 0
        self.__partido_activo = False
        self.__racha_actual = 0
        self.__mejor_racha = 0
    
    # Getters
    @property
    def jugador(self) -> Jugador:
        return self.__jugador
    
    @property
    def portero(self) -> Portero:
        return self.__portero
    
    @property
    def modo(self) -> str:
        return self.__modo
    
    @property
    def penales_totales(self) -> int:
        return self.__penales_totales
    
    @property
    def penales_jugados(self) -> int:
        return self.__penales_jugados
    
    @property
    def partido_activo(self) -> bool:
        return self.__partido_activo
    
    @property
    def racha_actual(self) -> int:
        return self.__racha_actual
    
    @property
    def mejor_racha(self) -> int:
        return self.__mejor_racha
    
    def iniciar_partido(self):
        """Inicia el partido"""
        self.__partido_activo = True
        self.__penales_jugados = 0
        self.__racha_actual = 0
        print(f"🎮 Partido iniciado: {self.__modo.upper()}")
        print(f"👤 {self.__jugador.nombre} vs 🧤 {self.__portero.nombre}")
    
    def ejecutar_penal(self, direccion: str, altura: str, potencia: int) -> Tuple[bool, Dict]:
        """
        Ejecuta un penal y determina el resultado
        Este método usa POLIMORFISMO: no importa qué tipo de portero sea,
        todos responden a predecir_tiro() y atajar()
        
        Args:
            direccion: 'izquierda', 'centro', 'derecha'
            altura: 'arriba', 'medio', 'abajo'
            potencia: valor entre 1-100
            
        Returns:
            Tuple[bool, Dict]: (fue_gol, info_detallada)
        """
        if not self.__partido_activo:
            raise Exception("El partido no está activo. Llama a iniciar_partido() primero.")
        
        # Validar que el partido no haya terminado
        if self.__verificar_fin_partido():
            return False, {'mensaje': 'El partido ya terminó', 'fin_partido': True}
        
        # El jugador ejecuta el tiro
        tiro = self.__jugador.tirar_penal(direccion, altura, potencia)
        
        # El portero intenta atajarlo (POLIMORFISMO aquí!)
        historial = self.__jugador.historial_tiros[:-1]  # Historial sin el tiro actual
        fue_atajado = self.__portero.atajar(tiro, historial)
        
        # Determinar resultado
        fue_gol = not fue_atajado
        tiro.fue_gol = fue_gol
        
        # Actualizar estadísticas
        if fue_gol:
            self.__jugador.registrar_gol()
            self.__racha_actual += 1
            if self.__racha_actual > self.__mejor_racha:
                self.__mejor_racha = self.__racha_actual
        else:
            self.__jugador.registrar_fallo()
            self.__racha_actual = 0
            
            # En modo supervivencia, un fallo termina el juego
            if self.__modo == self.MODO_SUPERVIVENCIA:
                self.__partido_activo = False
        
        self.__penales_jugados += 1
        
        # Verificar si el partido terminó
        fin_partido = self.__verificar_fin_partido()
        if fin_partido:
            self.__partido_activo = False
        
        # Preparar info detallada del resultado
        info = {
            'fue_gol': fue_gol,
            'tiro': {
                'direccion': tiro.direccion,
                'altura': tiro.altura,
                'potencia': tiro.potencia,
                'zona': tiro.obtener_zona()
            },
            'portero_fue_a': self.__portero._Portero__ultima_prediccion if hasattr(self.__portero, '_Portero__ultima_prediccion') else None,
            'penales_jugados': self.__penales_jugados,
            'penales_restantes': self.__penales_totales - self.__penales_jugados if self.__modo == self.MODO_TORNEO else None,
            'racha_actual': self.__racha_actual,
            'fin_partido': fin_partido
        }
        
        return fue_gol, info
    
    def __verificar_fin_partido(self) -> bool:
        """
        Verifica si el partido ha terminado según el modo
        
        Returns:
            bool: True si terminó, False si continúa
        """
        if self.__modo == self.MODO_PRACTICA:
            return False  # Nunca termina, es práctica libre
        
        elif self.__modo == self.MODO_TORNEO:
            return self.__penales_jugados >= self.__penales_totales
        
        elif self.__modo == self.MODO_SUPERVIVENCIA:
            # Termina cuando falla (se maneja en ejecutar_penal)
            return not self.__partido_activo
        
        return False
    
    def cambiar_portero(self, nuevo_portero: Portero):
        """
        Cambia el portero actual por uno nuevo
        Demuestra POLIMORFISMO: acepta cualquier tipo de Portero
        
        Args:
            nuevo_portero: nueva instancia de Portero
        """
        self.__portero = nuevo_portero
        print(f"🔄 Portero cambiado a: {nuevo_portero.nombre} ({nuevo_portero.nivel})")
    
    def cambiar_modo(self, nuevo_modo: str, penales_totales: int = 10):
        """
        Cambia el modo de juego
        
        Args:
            nuevo_modo: 'practica', 'torneo', 'supervivencia'
            penales_totales: número de penales (solo para torneo)
        """
        modos_validos = [self.MODO_PRACTICA, self.MODO_TORNEO, self.MODO_SUPERVIVENCIA]
        if nuevo_modo not in modos_validos:
            raise ValueError(f"Modo inválido. Usa: {modos_validos}")
        
        self.__modo = nuevo_modo
        self.__penales_totales = penales_totales
        self.__penales_jugados = 0
        self.__partido_activo = False
        print(f"🎮 Modo cambiado a: {nuevo_modo.upper()}")
    
    def obtener_resultado(self) -> Dict:
        """
        Obtiene el resultado completo del partido
        
        Returns:
            Dict con toda la información del partido
        """
        stats_jugador = self.__jugador.obtener_estadisticas()
        stats_portero = self.__portero.obtener_estadisticas()
        
        resultado = {
            'modo': self.__modo,
            'penales_jugados': self.__penales_jugados,
            'penales_totales': self.__penales_totales if self.__modo == self.MODO_TORNEO else 'Ilimitado',
            'partido_activo': self.__partido_activo,
            'racha_actual': self.__racha_actual,
            'mejor_racha': self.__mejor_racha,
            'jugador': stats_jugador,
            'portero': stats_portero,
            'ganador': self.__determinar_ganador()
        }
        
        return resultado
    
    def __determinar_ganador(self) -> str:
        """Determina quién ganó el partido"""
        if self.__modo == self.MODO_PRACTICA:
            return "N/A (Modo práctica)"
        
        if self.__jugador.goles > self.__jugador.fallos:
            return f"🏆 {self.__jugador.nombre}"
        elif self.__jugador.goles < self.__jugador.fallos:
            return f"🧤 {self.__portero.nombre}"
        else:
            return "🤝 Empate"
    
    def reiniciar_partido(self):
        """Reinicia el partido manteniendo el mismo modo y portero"""
        self.__penales_jugados = 0
        self.__partido_activo = False
        self.__racha_actual = 0
        self.__jugador.reiniciar_estadisticas()
        self.__portero.reiniciar_estadisticas()
        print("🔄 Partido reiniciado")
    
    def __str__(self) -> str:
        return (f"Partido {self.__modo.upper()} - "
                f"{self.__jugador.nombre} ({self.__jugador.goles}G) vs "
                f"{self.__portero.nombre} ({self.__portero.atajadas}A) - "
                f"Penales: {self.__penales_jugados}/{self.__penales_totales if self.__modo == self.MODO_TORNEO else '∞'}")
    
    def __repr__(self) -> str:
        return f"Partido(modo='{self.__modo}', jugador={self.__jugador.nombre}, portero={self.__portero.nombre})"