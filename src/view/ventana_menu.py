"""
VentanaMenu: Pantalla del menú principal
"""
import pygame
import sys
from view.config import *
from view.boton import Boton

class VentanaMenu:
    """Menú principal del juego"""
    
    def __init__(self, pantalla: pygame.Surface):
        """
        Constructor del menú
        
        Args:
            pantalla: superficie principal de pygame
        """
        self.pantalla = pantalla
        self.reloj = pygame.time.Clock()
        
        # Estado de configuración
        self.nombre_jugador = ""
        self.nivel_seleccionado = "facil"
        self.modo_seleccionado = "practica"
        self.penales_totales = 10
        self.input_activo = False
        
        # Crear botones
        self.__crear_botones()
        
        # Variables de animación
        self.tiempo_animacion = 0
    
    def __crear_botones(self):
        """Crea todos los botones del menú"""
        centro_x = ANCHO_VENTANA // 2
        
        # Botón jugar
        self.btn_jugar = Boton(
            centro_x - 150, 400, 300, 60,
            "JUGAR",
            VERDE_BOTON, VERDE_BOTON_HOVER,
            FUENTE_SUBTITULO
        )
        
        # Botones de nivel
        self.btn_facil = Boton(
            150, 300, 200, 50,
            "FÁCIL",
            VERDE_BOTON, VERDE_BOTON_HOVER,
            FUENTE_NORMAL
        )
        
        self.btn_medio = Boton(
            150, 370, 200, 50,
            "MEDIO",
            NARANJA, (200, 100, 20),
            FUENTE_NORMAL
        )
        
        self.btn_dificil = Boton(
            150, 440, 200, 50,
            "DIFÍCIL",
            ROJO, (180, 20, 50),
            FUENTE_NORMAL
        )
        
        # Botones de modo
        self.btn_practica = Boton(
            ANCHO_VENTANA - 350, 300, 200, 50,
            "PRÁCTICA",
            AZUL, AZUL_OSCURO,
            FUENTE_NORMAL
        )
        
        self.btn_torneo = Boton(
            ANCHO_VENTANA - 350, 370, 200, 50,
            "TORNEO",
            AZUL, AZUL_OSCURO,
            FUENTE_NORMAL
        )
        
        self.btn_supervivencia = Boton(
            ANCHO_VENTANA - 350, 440, 200, 50,
            "SUPERVIVENCIA",
            MORADO, (120, 70, 150),
            FUENTE_NORMAL
        )
        
        # Botón estadísticas
        self.btn_estadisticas = Boton(
            centro_x - 150, 500, 300, 50,
            "ESTADÍSTICAS",
            GRIS, GRIS_CLARO,
            FUENTE_NORMAL
        )
        
        # Botón salir
        self.btn_salir = Boton(
            centro_x - 100, 580, 200, 50,
            "SALIR",
            ROJO, (180, 20, 50),
            FUENTE_PEQUEÑA
        )
    
    def ejecutar(self) -> dict:
        """
        Ejecuta el bucle del menú
        
        Returns:
            dict: configuración seleccionada o None si se cierra
        """
        ejecutando = True
        
        while ejecutando:
            self.tiempo_animacion += 1
            self.reloj.tick(FPS)
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                # Manejar input de nombre
                if self.input_activo:
                    if evento.type == pygame.KEYDOWN:
                        if evento.key == pygame.K_RETURN:
                            self.input_activo = False
                        elif evento.key == pygame.K_BACKSPACE:
                            self.nombre_jugador = self.nombre_jugador[:-1]
                        elif len(self.nombre_jugador) < 15:
                            if evento.unicode.isprintable():
                                self.nombre_jugador += evento.unicode
                
                # Activar input al hacer click en el campo
                if evento.type == pygame.MOUSEBUTTONDOWN:
                    input_rect = pygame.Rect(ANCHO_VENTANA // 2 - 150, 220, 300, 50)
                    if input_rect.collidepoint(evento.pos):
                        self.input_activo = True
                    else:
                        self.input_activo = False
                
                # Manejar botones de nivel
                if self.btn_facil.manejar_evento(evento):
                    self.nivel_seleccionado = "facil"
                
                if self.btn_medio.manejar_evento(evento):
                    self.nivel_seleccionado = "medio"
                
                if self.btn_dificil.manejar_evento(evento):
                    self.nivel_seleccionado = "dificil"
                
                # Manejar botones de modo
                if self.btn_practica.manejar_evento(evento):
                    self.modo_seleccionado = "practica"
                
                if self.btn_torneo.manejar_evento(evento):
                    self.modo_seleccionado = "torneo"
                
                if self.btn_supervivencia.manejar_evento(evento):
                    self.modo_seleccionado = "supervivencia"
                
                # Botón jugar
                if self.btn_jugar.manejar_evento(evento):
                    if self.nombre_jugador.strip():
                        return {
                            'accion': 'jugar',
                            'nombre': self.nombre_jugador.strip(),
                            'nivel': self.nivel_seleccionado,
                            'modo': self.modo_seleccionado,
                            'penales': self.penales_totales
                        }
                
                # Botón estadísticas
                if self.btn_estadisticas.manejar_evento(evento):
                    return {'accion': 'estadisticas'}
                
                # Botón salir
                if self.btn_salir.manejar_evento(evento):
                    pygame.quit()
                    sys.exit()
            
            # Dibujar todo
            self.__dibujar()
        
        return None
    
    def __dibujar(self):
        """Dibuja todos los elementos del menú"""
        # Fondo degradado
        self.__dibujar_fondo()
        
        # Título con animación
        self.__dibujar_titulo()
        
        # Campo de nombre
        self.__dibujar_input_nombre()
        
        # Secciones de configuración
        self.__dibujar_seccion_nivel()
        self.__dibujar_seccion_modo()
        
        # Botones principales
        self.btn_jugar.dibujar(self.pantalla)
        self.btn_estadisticas.dibujar(self.pantalla)
        self.btn_salir.dibujar(self.pantalla)
        
        # Advertencia si no hay nombre
        if not self.nombre_jugador.strip():
            texto_aviso = FUENTE_PEQUEÑA.render("Ingresa tu nombre para jugar", True, ROJO)
            self.pantalla.blit(texto_aviso, (ANCHO_VENTANA // 2 - 150, 350))
        
        pygame.display.flip()
    
    def __dibujar_fondo(self):
        """Dibuja el fondo con degradado"""
        for y in range(ALTO_VENTANA):
            factor = y / ALTO_VENTANA
            color = (
                int(VERDE_OSCURO[0] + (VERDE_CESPED[0] - VERDE_OSCURO[0]) * factor),
                int(VERDE_OSCURO[1] + (VERDE_CESPED[1] - VERDE_OSCURO[1]) * factor),
                int(VERDE_OSCURO[2] + (VERDE_CESPED[2] - VERDE_OSCURO[2]) * factor)
            )
            pygame.draw.line(self.pantalla, color, (0, y), (ANCHO_VENTANA, y))
    
    def __dibujar_titulo(self):
        """Dibuja el título animado"""
        # Animación de rebote suave
        offset_y = abs((self.tiempo_animacion % 120) - 60) // 3
        
        # Sombra del título
        titulo_sombra = FUENTE_TITULO.render("PENALES IA", True, NEGRO)
        rect_sombra = titulo_sombra.get_rect(center=(ANCHO_VENTANA // 2 + 3, 80 + offset_y + 3))
        self.pantalla.blit(titulo_sombra, rect_sombra)
        
        # Título principal
        titulo = FUENTE_TITULO.render("PENALES IA", True, AMARILLO)
        rect_titulo = titulo.get_rect(center=(ANCHO_VENTANA // 2, 80 + offset_y))
        self.pantalla.blit(titulo, rect_titulo)
        
        # Subtítulo
        subtitulo = FUENTE_PEQUEÑA.render("Juego de penales con Inteligencia Artificial", True, BLANCO)
        rect_sub = subtitulo.get_rect(center=(ANCHO_VENTANA // 2, 140))
        self.pantalla.blit(subtitulo, rect_sub)
    
    def __dibujar_input_nombre(self):
        """Dibuja el campo de entrada de nombre"""
        # Etiqueta
        etiqueta = FUENTE_NORMAL.render("Nombre del Jugador:", True, BLANCO)
        self.pantalla.blit(etiqueta, (ANCHO_VENTANA // 2 - 150, 180))
        
        # Campo de input
        input_rect = pygame.Rect(ANCHO_VENTANA // 2 - 150, 220, 300, 50)
        color_input = AMARILLO if self.input_activo else BLANCO
        pygame.draw.rect(self.pantalla, color_input, input_rect, 3, border_radius=5)
        
        # Texto ingresado
        texto_nombre = FUENTE_NORMAL.render(self.nombre_jugador, True, BLANCO)
        self.pantalla.blit(texto_nombre, (input_rect.x + 10, input_rect.y + 10))
        
        # Cursor parpadeante
        if self.input_activo and (self.tiempo_animacion // 30) % 2 == 0:
            cursor_x = input_rect.x + 10 + texto_nombre.get_width() + 5
            pygame.draw.line(self.pantalla, BLANCO, 
                           (cursor_x, input_rect.y + 10),
                           (cursor_x, input_rect.y + 40), 2)
    
    def __dibujar_seccion_nivel(self):
        """Dibuja la sección de selección de nivel"""
        # Título de sección
        titulo = FUENTE_NORMAL.render("Nivel:", True, BLANCO)
        self.pantalla.blit(titulo, (150, 260))
        
        # Botones
        self.btn_facil.dibujar(self.pantalla)
        self.btn_medio.dibujar(self.pantalla)
        self.btn_dificil.dibujar(self.pantalla)
        
        # Indicador de selección
        if self.nivel_seleccionado == "facil":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_facil.rect, 4, border_radius=10)
        elif self.nivel_seleccionado == "medio":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_medio.rect, 4, border_radius=10)
        elif self.nivel_seleccionado == "dificil":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_dificil.rect, 4, border_radius=10)
        
        # Descripción del nivel
        descripcion = NIVELES_INFO[self.nivel_seleccionado]['descripcion']
        texto_desc = FUENTE_MINI.render(descripcion, True, BLANCO)
        self.pantalla.blit(texto_desc, (150, 510))
    
    def __dibujar_seccion_modo(self):
        """Dibuja la sección de selección de modo"""
        # Título de sección
        titulo = FUENTE_NORMAL.render("Modo:", True, BLANCO)
        self.pantalla.blit(titulo, (ANCHO_VENTANA - 350, 260))
        
        # Botones
        self.btn_practica.dibujar(self.pantalla)
        self.btn_torneo.dibujar(self.pantalla)
        self.btn_supervivencia.dibujar(self.pantalla)
        
        # Indicador de selección
        if self.modo_seleccionado == "practica":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_practica.rect, 4, border_radius=10)
        elif self.modo_seleccionado == "torneo":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_torneo.rect, 4, border_radius=10)
        elif self.modo_seleccionado == "supervivencia":
            pygame.draw.rect(self.pantalla, AMARILLO, self.btn_supervivencia.rect, 4, border_radius=10)
        
        # Descripción del modo
        descripcion = MODOS_INFO[self.modo_seleccionado]['descripcion']
        texto_desc = FUENTE_MINI.render(descripcion, True, BLANCO)
        self.pantalla.blit(texto_desc, (ANCHO_VENTANA - 350, 510))