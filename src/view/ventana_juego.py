"""
VentanaJuego: Pantalla principal donde se juegan los penales
"""
import pygame
import math
from view.config import *
from view.boton import Boton
from controller.juego_controller import JuegoController

class VentanaJuego:
    """Ventana principal del juego de penales"""
    
    def __init__(self, pantalla: pygame.Surface, controlador: JuegoController):
        """
        Constructor de la ventana de juego
        
        Args:
            pantalla: superficie principal de pygame
            controlador: controlador del juego
        """
        self.pantalla = pantalla
        self.controlador = controlador
        self.reloj = pygame.time.Clock()
        
        # Estado del tiro
        self.direccion_seleccionada = None
        self.altura_seleccionada = None
        self.potencia = 75
        self.modo_seleccion = "direccion"  # "direccion", "altura", "potencia"
        
        # Animación
        self.animando = False
        self.frame_animacion = 0
        self.resultado_actual = None
        self.mostrar_resultado = False
        self.tiempo_resultado = 0
        
        # Posiciones del balón y portero
        self.balon_x = BALON_X
        self.balon_y = BALON_Y
        self.portero_x = PORTERIA_X + PORTERIA_ANCHO // 2
        self.portero_y = PORTERIA_Y + PORTERIA_ALTO // 2
        
        # Crear botones
        self.__crear_botones()
    
    def __crear_botones(self):
        """Crea los botones de control"""
        # Botones de dirección
        self.btn_izquierda = Boton(
            50, ALTO_VENTANA - 150, 120, 50,
            "IZQ", AZUL, AZUL_OSCURO, FUENTE_PEQUEÑA
        )
        
        self.btn_centro = Boton(
            190, ALTO_VENTANA - 150, 120, 50,
            "CEN", AZUL, AZUL_OSCURO, FUENTE_PEQUEÑA
        )
        
        self.btn_derecha = Boton(
            330, ALTO_VENTANA - 150, 120, 50,
            "DER", AZUL, AZUL_OSCURO, FUENTE_PEQUEÑA
        )
        
        # Botones de altura
        self.btn_arriba = Boton(
            470, ALTO_VENTANA - 150, 120, 50,
            "ARR", NARANJA, (200, 100, 20), FUENTE_PEQUEÑA
        )
        
        self.btn_medio = Boton(
            610, ALTO_VENTANA - 150, 120, 50,
            "MED", NARANJA, (200, 100, 20), FUENTE_PEQUEÑA
        )
        
        self.btn_abajo = Boton(
            750, ALTO_VENTANA - 150, 120, 50,
            "ABA", NARANJA, (200, 100, 20), FUENTE_PEQUEÑA
        )
        
        # Botón tirar
        self.btn_tirar = Boton(
            ANCHO_VENTANA - 250, ALTO_VENTANA - 150, 200, 80,
            "TIRAR", VERDE_BOTON, VERDE_BOTON_HOVER, FUENTE_SUBTITULO
        )
        
        # Botón volver al menú
        self.btn_menu = Boton(
            20, 20, 150, 40,
            "⬅MENÚ", GRIS, GRIS_CLARO, FUENTE_PEQUEÑA
        )
    
    def ejecutar(self) -> str:
        """
        Ejecuta el bucle principal del juego
        
        Returns:
            str: 'menu' para volver al menú, 'continuar' para seguir jugando
        """
        ejecutando = True
        
        while ejecutando:
            self.reloj.tick(FPS)
            
            # Manejar eventos
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return 'salir'
                
                # Si está animando, no procesar inputs
                if self.animando:
                    continue
                
                # Botón menú
                if self.btn_menu.manejar_evento(evento):
                    return 'menu'
                
                # Botones de dirección
                if self.btn_izquierda.manejar_evento(evento):
                    self.direccion_seleccionada = "izquierda"
                
                if self.btn_centro.manejar_evento(evento):
                    self.direccion_seleccionada = "centro"
                
                if self.btn_derecha.manejar_evento(evento):
                    self.direccion_seleccionada = "derecha"
                
                # Botones de altura
                if self.btn_arriba.manejar_evento(evento):
                    self.altura_seleccionada = "arriba"
                
                if self.btn_medio.manejar_evento(evento):
                    self.altura_seleccionada = "medio"
                
                if self.btn_abajo.manejar_evento(evento):
                    self.altura_seleccionada = "abajo"
                
                # Control de potencia con teclas
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP and self.potencia < 100:
                        self.potencia += 5
                    elif evento.key == pygame.K_DOWN and self.potencia > 20:
                        self.potencia -= 5
                
                # Botón tirar
                if self.btn_tirar.manejar_evento(evento):
                    if self.direccion_seleccionada and self.altura_seleccionada:
                        self.__ejecutar_tiro()
            
            # Actualizar animación
            if self.animando:
                self.__actualizar_animacion()
            
            # Dibujar todo
            self.__dibujar()
            
            # Verificar fin del partido
            if not self.controlador.hay_partido_activo() and not self.animando:
                return 'menu'
        
        return 'menu'
    
    def __ejecutar_tiro(self):
        """Ejecuta un tiro y comienza la animación"""
        try:
            # Ejecutar el tiro en el controlador
            fue_gol, info = self.controlador.ejecutar_tiro(
                self.direccion_seleccionada,
                self.altura_seleccionada,
                self.potencia
            )
            
            self.resultado_actual = {
                'fue_gol': fue_gol,
                'info': info
            }
            
            # Iniciar animación
            self.animando = True
            self.frame_animacion = 0
            
        except Exception as e:
            print(f"Error al ejecutar tiro: {e}")
    
    def __actualizar_animacion(self):
        """Actualiza la animación del tiro"""
        self.frame_animacion += 1
        
        # Duración de la animación: 90 frames (1.5 segundos a 60 FPS)
        duracion_total = 90
        
        if self.frame_animacion < duracion_total:
            progreso = self.frame_animacion / duracion_total
            
            # Calcular posición del balón (parábola)
            inicio_x = BALON_X
            inicio_y = BALON_Y
            
            # Posición final según dirección y altura
            fin_x, fin_y = self.__calcular_posicion_final()
            
            # Interpolación con parábola
            self.balon_x = inicio_x + (fin_x - inicio_x) * progreso
            
            # Movimiento parabólico (sube y baja)
            altura_maxima = -150
            self.balon_y = inicio_y + (fin_y - inicio_y) * progreso + \
                          altura_maxima * math.sin(progreso * math.pi)
            
            # Mover portero (se mueve más rápido al principio)
            if self.frame_animacion < 40:
                prediccion_x, prediccion_y = self.__calcular_posicion_portero()
                self.portero_x += (prediccion_x - self.portero_x) * 0.15
                self.portero_y += (prediccion_y - self.portero_y) * 0.15
        
        else:
            # Animación terminada
            self.animando = False
            self.mostrar_resultado = True
            self.tiempo_resultado = 0
            
            # Resetear posiciones
            self.balon_x = BALON_X
            self.balon_y = BALON_Y
            self.portero_x = PORTERIA_X + PORTERIA_ANCHO // 2
            self.portero_y = PORTERIA_Y + PORTERIA_ALTO // 2
            
            # Resetear selección
            self.direccion_seleccionada = None
            self.altura_seleccionada = None
    
    def __calcular_posicion_final(self) -> tuple:
        """Calcula la posición final del balón según dirección y altura"""
        # Posición X según dirección
        if self.direccion_seleccionada == "izquierda":
            fin_x = PORTERIA_X + ZONA_ANCHO // 2
        elif self.direccion_seleccionada == "centro":
            fin_x = PORTERIA_X + PORTERIA_ANCHO // 2
        else:  # derecha
            fin_x = PORTERIA_X + PORTERIA_ANCHO - ZONA_ANCHO // 2
        
        # Posición Y según altura
        if self.altura_seleccionada == "arriba":
            fin_y = PORTERIA_Y + ZONA_ALTO // 2
        elif self.altura_seleccionada == "medio":
            fin_y = PORTERIA_Y + PORTERIA_ALTO // 2
        else:  # abajo
            fin_y = PORTERIA_Y + PORTERIA_ALTO - ZONA_ALTO // 2
        
        return fin_x, fin_y
    
    def __calcular_posicion_portero(self) -> tuple:
        """Calcula hacia dónde debe moverse el portero según su predicción IA"""
        # Obtener el portero del controlador
        info_portero = self.controlador.obtener_info_portero_actual()
        historial = self.controlador.obtener_historial_completo()
        
        if not historial:
            # Si no hay historial, posición central
            return PORTERIA_X + PORTERIA_ANCHO // 2, PORTERIA_Y + PORTERIA_ALTO // 2
        
        # Usar el portero real del modelo para predecir
        # Necesitamos acceder al portero directamente
        portero = self.controlador._JuegoController__portero
        
        try:
            # El portero predice usando su IA (POLIMORFISMO en acción!)
            dir_predicha, alt_predicha = portero.predecir_tiro(historial)
            
            # Convertir predicción a posición en pantalla
            if dir_predicha == "izquierda":
                pred_x = PORTERIA_X + ZONA_ANCHO // 2
            elif dir_predicha == "centro":
                pred_x = PORTERIA_X + PORTERIA_ANCHO // 2
            else:  # derecha
                pred_x = PORTERIA_X + PORTERIA_ANCHO - ZONA_ANCHO // 2
            
            if alt_predicha == "arriba":
                pred_y = PORTERIA_Y + ZONA_ALTO // 2
            elif alt_predicha == "medio":
                pred_y = PORTERIA_Y + PORTERIA_ALTO // 2
            else:  # abajo
                pred_y = PORTERIA_Y + PORTERIA_ALTO - ZONA_ALTO // 2
            
            return pred_x, pred_y
            
        except Exception as e:
            print(f"Error en predicción del portero: {e}")
            # Fallback a posición central
            return PORTERIA_X + PORTERIA_ANCHO // 2, PORTERIA_Y + PORTERIA_ALTO // 2
    
    def __dibujar(self):
        """Dibuja todos los elementos del juego"""
        # Fondo (césped)
        self.pantalla.fill(VERDE_CESPED)
        
        # Dibujar cancha
        self.__dibujar_cancha()
        
        # Dibujar portería
        self.__dibujar_porteria()
        
        # Dibujar portero
        self.__dibujar_portero()
        
        # Dibujar balón
        self.__dibujar_balon()
        
        # Panel de información
        self.__dibujar_panel_info()
        
        # Botones de control (solo si no está animando)
        if not self.animando:
            self.__dibujar_controles()
        
        # Mostrar resultado
        if self.mostrar_resultado:
            self.__dibujar_resultado()
            self.tiempo_resultado += 1
            if self.tiempo_resultado > 120:  # 2 segundos
                self.mostrar_resultado = False
        
        pygame.display.flip()
    
    def __dibujar_cancha(self):
        """Dibuja líneas de la cancha"""
        # Línea central
        pygame.draw.line(self.pantalla, BLANCO, 
                        (0, ALTO_VENTANA // 2), 
                        (ANCHO_VENTANA, ALTO_VENTANA // 2), 3)
        
        # Área del penal
        pygame.draw.rect(self.pantalla, BLANCO,
                        (PORTERIA_X - 50, PORTERIA_Y - 20,
                         PORTERIA_ANCHO + 100, PORTERIA_ALTO + 40), 3)
    
    def __dibujar_porteria(self):
        """Dibuja la portería con las zonas"""
        # Marco de la portería
        pygame.draw.rect(self.pantalla, BLANCO,
                        (PORTERIA_X, PORTERIA_Y, PORTERIA_ANCHO, PORTERIA_ALTO), 5)
        
        # Red (efecto de red)
        for i in range(0, PORTERIA_ANCHO, 20):
            pygame.draw.line(self.pantalla, GRIS_CLARO,
                           (PORTERIA_X + i, PORTERIA_Y),
                           (PORTERIA_X + i, PORTERIA_Y + PORTERIA_ALTO), 1)
        
        for i in range(0, PORTERIA_ALTO, 20):
            pygame.draw.line(self.pantalla, GRIS_CLARO,
                           (PORTERIA_X, PORTERIA_Y + i),
                           (PORTERIA_X + PORTERIA_ANCHO, PORTERIA_Y + i), 1)
        
        # Divisiones de zonas (3x3)
        for i in range(1, 3):
            # Líneas verticales
            pygame.draw.line(self.pantalla, AMARILLO,
                           (PORTERIA_X + i * ZONA_ANCHO, PORTERIA_Y),
                           (PORTERIA_X + i * ZONA_ANCHO, PORTERIA_Y + PORTERIA_ALTO), 2)
            # Líneas horizontales
            pygame.draw.line(self.pantalla, AMARILLO,
                           (PORTERIA_X, PORTERIA_Y + i * ZONA_ALTO),
                           (PORTERIA_X + PORTERIA_ANCHO, PORTERIA_Y + i * ZONA_ALTO), 2)
    
    def __dibujar_portero(self):
        """Dibuja el portero"""
        # Cuerpo del portero (rectángulo)
        portero_ancho = 40
        portero_alto = 60
        pygame.draw.rect(self.pantalla, NARANJA,
                        (int(self.portero_x - portero_ancho // 2),
                         int(self.portero_y - portero_alto // 2),
                         portero_ancho, portero_alto),
                        border_radius=10)
        
        # Cabeza
        pygame.draw.circle(self.pantalla, (255, 220, 177),
                          (int(self.portero_x), int(self.portero_y - portero_alto // 2 - 15)),
                          15)
        
        # Guantes
        pygame.draw.circle(self.pantalla, AMARILLO,
                          (int(self.portero_x - 25), int(self.portero_y)), 8)
        pygame.draw.circle(self.pantalla, AMARILLO,
                          (int(self.portero_x + 25), int(self.portero_y)), 8)
    
    def __dibujar_balon(self):
        """Dibuja el balón"""
        pygame.draw.circle(self.pantalla, BLANCO,
                          (int(self.balon_x), int(self.balon_y)),
                          BALON_RADIO)
        pygame.draw.circle(self.pantalla, NEGRO,
                          (int(self.balon_x), int(self.balon_y)),
                          BALON_RADIO, 2)
        
        # Detalles del balón (pentágonos)
        pygame.draw.circle(self.pantalla, NEGRO,
                          (int(self.balon_x), int(self.balon_y)),
                          8)
    
    def __dibujar_panel_info(self):
        """Dibuja el panel de información superior"""
        # Fondo del panel
        pygame.draw.rect(self.pantalla, (0, 0, 0, 128),
                        (0, 0, ANCHO_VENTANA, 100))
        
        # Obtener estado del partido
        estado = self.controlador.obtener_estado_partido()
        stats_jugador = self.controlador.obtener_estadisticas_jugador()
        stats_portero = self.controlador.obtener_estadisticas_portero()
        
        # Información del jugador
        texto_jugador = FUENTE_NORMAL.render(
            f"Jugador: {estado['jugador']} - {stats_jugador['goles']}G / {stats_jugador['fallos']}F",
            True, BLANCO
        )
        self.pantalla.blit(texto_jugador, (20, 20))
        
        # Información del portero
        texto_portero = FUENTE_NORMAL.render(
            f"Portero: {estado['portero']} ({estado['nivel_portero']}) - {stats_portero['atajadas']}A",
            True, BLANCO
        )
        self.pantalla.blit(texto_portero, (20, 55))
        
        # Información del partido
        if estado['modo'] == 'torneo':
            texto_partido = FUENTE_NORMAL.render(
                f"Penales: {estado['penales_jugados']}/{estado['penales_totales']} | Racha: {estado['racha_actual']}",
                True, AMARILLO
            )
        else:
            texto_partido = FUENTE_NORMAL.render(
                f"Penales: {estado['penales_jugados']} | Racha: {estado['racha_actual']}",
                True, AMARILLO
            )
        
        texto_rect = texto_partido.get_rect(right=ANCHO_VENTANA - 20, top=35)
        self.pantalla.blit(texto_partido, texto_rect)
        
        # Botón menú
        self.btn_menu.dibujar(self.pantalla)
    
    def __dibujar_controles(self):
        """Dibuja los controles de tiro"""
        # Fondo de controles
        pygame.draw.rect(self.pantalla, (0, 0, 0, 180),
                        (0, ALTO_VENTANA - 200, ANCHO_VENTANA, 200))
        
        # Botones de dirección
        self.btn_izquierda.dibujar(self.pantalla)
        self.btn_centro.dibujar(self.pantalla)
        self.btn_derecha.dibujar(self.pantalla)
        
        # Indicador de dirección seleccionada
        if self.direccion_seleccionada == "izquierda":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_izquierda.rect, 4, border_radius=10)
        elif self.direccion_seleccionada == "centro":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_centro.rect, 4, border_radius=10)
        elif self.direccion_seleccionada == "derecha":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_derecha.rect, 4, border_radius=10)
        
        # Botones de altura
        self.btn_arriba.dibujar(self.pantalla)
        self.btn_medio.dibujar(self.pantalla)
        self.btn_abajo.dibujar(self.pantalla)
        
        # Indicador de altura seleccionada
        if self.altura_seleccionada == "arriba":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_arriba.rect, 4, border_radius=10)
        elif self.altura_seleccionada == "medio":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_medio.rect, 4, border_radius=10)
        elif self.altura_seleccionada == "abajo":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_abajo.rect, 4, border_radius=10)
        
        # Barra de potencia
        self.__dibujar_barra_potencia()
        
        # Botón tirar
        if self.direccion_seleccionada and self.altura_seleccionada:
            self.btn_tirar.activar()
        else:
            self.btn_tirar.desactivar()
        
        self.btn_tirar.dibujar(self.pantalla)
    
    def __dibujar_barra_potencia(self):
        """Dibuja la barra de potencia"""
        barra_x = 50
        barra_y = ALTO_VENTANA - 80
        barra_ancho = 800
        barra_alto = 30
        
        # Título
        texto = FUENTE_PEQUEÑA.render("Potencia (↑↓):", True, BLANCO)
        self.pantalla.blit(texto, (barra_x, barra_y - 30))
        
        # Fondo de la barra
        pygame.draw.rect(self.pantalla, GRIS,
                        (barra_x, barra_y, barra_ancho, barra_alto),
                        border_radius=5)
        
        # Barra de potencia actual
        color_potencia = self.__calcular_color_potencia()
        ancho_actual = int(barra_ancho * (self.potencia / 100))
        pygame.draw.rect(self.pantalla, color_potencia,
                        (barra_x, barra_y, ancho_actual, barra_alto),
                        border_radius=5)
        
        # Borde
        pygame.draw.rect(self.pantalla, BLANCO,
                        (barra_x, barra_y, barra_ancho, barra_alto),
                        3, border_radius=5)
        
        # Texto de potencia
        texto_pot = FUENTE_NORMAL.render(f"{self.potencia}%", True, BLANCO)
        self.pantalla.blit(texto_pot, (barra_x + barra_ancho + 20, barra_y - 5))
    
    def __calcular_color_potencia(self) -> tuple:
        """Calcula el color de la barra según la potencia"""
        if self.potencia < 40:
            return AMARILLO
        elif self.potencia < 70:
            return NARANJA
        else:
            return ROJO
    
    def __dibujar_resultado(self):
        """Dibuja el resultado del último tiro"""
        if not self.resultado_actual:
            return
        
        fue_gol = self.resultado_actual['fue_gol']
        
        # Fondo semi-transparente
        overlay = pygame.Surface((ANCHO_VENTANA, ALTO_VENTANA))
        overlay.set_alpha(200)
        overlay.fill(NEGRO)
        self.pantalla.blit(overlay, (0, 0))
        
        # Texto del resultado
        if fue_gol:
            texto_principal = FUENTE_TITULO.render("GOL!", True, VERDE_BOTON)
            texto_secundario = FUENTE_NORMAL.render("Excelente tiro!", True, BLANCO)
        else:
            texto_principal = FUENTE_TITULO.render("ATAJADO!", True, ROJO)
            texto_secundario = FUENTE_NORMAL.render("El portero lo detuvo", True, BLANCO)
        
        # Centrar textos
        rect_principal = texto_principal.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA // 2 - 50))
        rect_secundario = texto_secundario.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA // 2 + 30))
        
        self.pantalla.blit(texto_principal, rect_principal)
        self.pantalla.blit(texto_secundario, rect_secundario)
        
        # Info adicional
        info = self.resultado_actual['info']
        if 'racha_actual' in info and info['racha_actual'] > 1:
            texto_racha = FUENTE_NORMAL.render(
                f"Racha: {info['racha_actual']} goles!",
                True, AMARILLO
            )
            rect_racha = texto_racha.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA // 2 + 80))
            self.pantalla.blit(texto_racha, rect_racha)