"""
Clase Boton: Componente reutilizable para botones en Pygame
"""
import pygame
from view.config import *

class Boton:
    """Clase para crear y manejar botones interactivos"""
    
    def __init__(self, x: int, y: int, ancho: int, alto: int, texto: str, 
                 color: tuple = VERDE_BOTON, color_hover: tuple = VERDE_BOTON_HOVER,
                 fuente: pygame.font.Font = None):
        """
        Constructor del botón
        
        Args:
            x, y: posición del botón
            ancho, alto: dimensiones
            texto: texto del botón
            color: color normal
            color_hover: color al pasar el mouse
            fuente: fuente del texto (None usa FUENTE_NORMAL)
        """
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.texto = texto
        self.color = color
        self.color_hover = color_hover
        self.color_actual = color
        self.fuente = fuente if fuente else FUENTE_NORMAL
        self.hover = False
        self.activo = True
    
    def dibujar(self, pantalla: pygame.Surface):
        """
        Dibuja el botón en la pantalla
        
        Args:
            pantalla: superficie de pygame donde dibujar
        """
        if not self.activo:
            color_usado = GRIS
        else:
            color_usado = self.color_actual
        
        # Dibujar rectángulo del botón con bordes redondeados
        pygame.draw.rect(pantalla, color_usado, self.rect, border_radius=10)
        pygame.draw.rect(pantalla, NEGRO, self.rect, 3, border_radius=10)
        
        # Dibujar texto centrado
        texto_render = self.fuente.render(self.texto, True, BLANCO)
        texto_rect = texto_render.get_rect(center=self.rect.center)
        pantalla.blit(texto_render, texto_rect)
    
    def manejar_evento(self, evento: pygame.event.Event) -> bool:
        """
        Maneja eventos del mouse
        
        Args:
            evento: evento de pygame
            
        Returns:
            bool: True si el botón fue clickeado
        """
        if not self.activo:
            return False
        
        if evento.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(evento.pos)
            self.color_actual = self.color_hover if self.hover else self.color
        
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:  # Click izquierdo
                if self.rect.collidepoint(evento.pos):
                    return True
        
        return False
    
    def esta_hover(self, pos_mouse: tuple) -> bool:
        """
        Verifica si el mouse está sobre el botón
        
        Args:
            pos_mouse: posición del mouse (x, y)
            
        Returns:
            bool: True si está sobre el botón
        """
        return self.rect.collidepoint(pos_mouse)
    
    def cambiar_texto(self, nuevo_texto: str):
        """Cambia el texto del botón"""
        self.texto = nuevo_texto
    
    def activar(self):
        """Activa el botón"""
        self.activo = True
    
    def desactivar(self):
        """Desactiva el botón"""
        self.activo = False