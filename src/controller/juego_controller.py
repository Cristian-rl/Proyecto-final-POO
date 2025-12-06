"""
JuegoController: Controlador principal del juego
Conecta el MODEL con la VIEW (MVC)
"""
from typing import Dict, Tuple, Optional
from model.jugador import Jugador
from model.portero import Portero
from model.portero_basico import PorteroBasico
from model.portero_intermedio import PorteroIntermedio
from model.portero_avanzado import PorteroAvanzado
from model.partido import Partido

class JuegoController:
    """Controlador que orquesta toda la lógica del juego"""
    
    def __init__(self):
        """Constructor del controlador"""
        self.__jugador: Optional[Jugador] = None
        self.__portero: Optional[Portero] = None
        self.__partido: Optional[Partido] = None
        self.__niveles_disponibles = {
            'facil': PorteroBasico,
            'medio': PorteroIntermedio,
            'dificil': PorteroAvanzado
        }
    
    def inicializar_juego(self, nombre_jugador: str, nivel_portero: str = 'facil', 
                          modo: str = 'practica', penales_totales: int = 10) -> bool:
        """
        Inicializa un nuevo juego
        
        Args:
            nombre_jugador: nombre del jugador
            nivel_portero: 'facil', 'medio', 'dificil'
            modo: 'practica', 'torneo', 'supervivencia'
            penales_totales: número de penales (solo para torneo)
            
        Returns:
            bool: True si se inicializó correctamente
        """
        try:
            # Validar nivel
            if nivel_portero not in self.__niveles_disponibles:
                raise ValueError(f"Nivel inválido: {nivel_portero}")
            
            # Crear jugador
            self.__jugador = Jugador(nombre_jugador)
            
            # Crear portero según el nivel (POLIMORFISMO)
            clase_portero = self.__niveles_disponibles[nivel_portero]
            
            if nivel_portero == 'facil':
                self.__portero = clase_portero("Portero Novato")
            elif nivel_portero == 'medio':
                self.__portero = clase_portero("Portero Experimentado")
            else:
                self.__portero = clase_portero("Portero Maestro")
            
            # Crear partido
            self.__partido = Partido(self.__jugador, self.__portero, modo, penales_totales)
            self.__partido.iniciar_partido()
            
            return True
            
        except Exception as e:
            print(f"Error al inicializar juego: {e}")
            return False
    
    def ejecutar_tiro(self, direccion: str, altura: str, potencia: int) -> Tuple[bool, Dict]:
        """
        Ejecuta un tiro de penal
        
        Args:
            direccion: 'izquierda', 'centro', 'derecha'
            altura: 'arriba', 'medio', 'abajo'
            potencia: 1-100
            
        Returns:
            Tuple[bool, Dict]: (fue_gol, información_detallada)
        """
        if not self.__partido:
            raise Exception("No hay partido activo. Llama a inicializar_juego() primero.")
        
        return self.__partido.ejecutar_penal(direccion, altura, potencia)
    
    def cambiar_nivel_portero(self, nuevo_nivel: str) -> bool:
        """
        Cambia el nivel del portero
        
        Args:
            nuevo_nivel: 'facil', 'medio', 'dificil'
            
        Returns:
            bool: True si se cambió correctamente
        """
        try:
            if nuevo_nivel not in self.__niveles_disponibles:
                return False
            
            clase_portero = self.__niveles_disponibles[nuevo_nivel]
            
            if nuevo_nivel == 'facil':
                nuevo_portero = clase_portero("Portero Novato")
            elif nuevo_nivel == 'medio':
                nuevo_portero = clase_portero("Portero Experimentado")
            else:
                nuevo_portero = clase_portero("Portero Maestro")
            
            self.__partido.cambiar_portero(nuevo_portero)
            self.__portero = nuevo_portero
            
            return True
            
        except Exception as e:
            print(f"Error al cambiar portero: {e}")
            return False
    
    def cambiar_modo_juego(self, nuevo_modo: str, penales_totales: int = 10) -> bool:
        """
        Cambia el modo de juego
        
        Args:
            nuevo_modo: 'practica', 'torneo', 'supervivencia'
            penales_totales: número de penales (solo torneo)
            
        Returns:
            bool: True si se cambió correctamente
        """
        try:
            self.__partido.cambiar_modo(nuevo_modo, penales_totales)
            return True
        except Exception as e:
            print(f"Error al cambiar modo: {e}")
            return False
    
    def obtener_estadisticas_jugador(self) -> Optional[Dict]:
        """
        Obtiene las estadísticas del jugador
        
        Returns:
            Dict con estadísticas o None si no hay jugador
        """
        if not self.__jugador:
            return None
        return self.__jugador.obtener_estadisticas()
    
    def obtener_estadisticas_portero(self) -> Optional[Dict]:
        """
        Obtiene las estadísticas del portero
        
        Returns:
            Dict con estadísticas o None si no hay portero
        """
        if not self.__portero:
            return None
        return self.__portero.obtener_estadisticas()
    
    def obtener_resultado_partido(self) -> Optional[Dict]:
        """
        Obtiene el resultado completo del partido
        
        Returns:
            Dict con toda la información o None si no hay partido
        """
        if not self.__partido:
            return None
        return self.__partido.obtener_resultado()
    
    def obtener_estado_partido(self) -> Dict:
        """
        Obtiene el estado actual del partido
        
        Returns:
            Dict con información del estado
        """
        if not self.__partido:
            return {'activo': False}
        
        return {
            'activo': self.__partido.partido_activo,
            'modo': self.__partido.modo,
            'penales_jugados': self.__partido.penales_jugados,
            'penales_totales': self.__partido.penales_totales,
            'racha_actual': self.__partido.racha_actual,
            'mejor_racha': self.__partido.mejor_racha,
            'jugador': self.__jugador.nombre if self.__jugador else None,
            'portero': self.__portero.nombre if self.__portero else None,
            'nivel_portero': self.__portero.nivel if self.__portero else None
        }
    
    def reiniciar_partido(self) -> bool:
        """
        Reinicia el partido actual
        
        Returns:
            bool: True si se reinició correctamente
        """
        try:
            if self.__partido:
                self.__partido.reiniciar_partido()
                return True
            return False
        except Exception as e:
            print(f"Error al reiniciar partido: {e}")
            return False
    
    def hay_partido_activo(self) -> bool:
        """
        Verifica si hay un partido en curso
        
        Returns:
            bool: True si hay partido activo
        """
        return self.__partido is not None and self.__partido.partido_activo
    
    def obtener_historial_completo(self) -> Optional[list]:
        """
        Obtiene el historial completo de tiros
        
        Returns:
            Lista de tiros o None si no hay jugador
        """
        if not self.__jugador:
            return None
        return self.__jugador.historial_tiros
    
    def obtener_info_portero_actual(self) -> Optional[Dict]:
        """
        Obtiene información del portero actual
        
        Returns:
            Dict con info del portero o None
        """
        if not self.__portero:
            return None
        
        return {
            'nombre': self.__portero.nombre,
            'nivel': self.__portero.nivel,
            'atajadas': self.__portero.atajadas,
            'goles_recibidos': self.__portero.goles_recibidos
        }
    
    def validar_entrada_tiro(self, direccion: str, altura: str, potencia: int) -> Tuple[bool, str]:
        """
        Valida que los parámetros del tiro sean correctos
        
        Args:
            direccion: dirección del tiro
            altura: altura del tiro
            potencia: potencia del tiro
            
        Returns:
            Tuple[bool, str]: (es_valido, mensaje_error)
        """
        direcciones_validas = ['izquierda', 'centro', 'derecha']
        alturas_validas = ['arriba', 'medio', 'abajo']
        
        if direccion not in direcciones_validas:
            return False, f"Dirección inválida. Usa: {direcciones_validas}"
        
        if altura not in alturas_validas:
            return False, f"Altura inválida. Usa: {alturas_validas}"
        
        if not isinstance(potencia, int) or potencia < 1 or potencia > 100:
            return False, "Potencia debe ser un número entre 1 y 100"
        
        return True, "OK"
    
    def __str__(self) -> str:
        if not self.__partido:
            return "JuegoController: Sin partido activo"
        return f"JuegoController: {self.__partido}"
    
    def __repr__(self) -> str:
        return f"JuegoController(activo={self.hay_partido_activo()})"