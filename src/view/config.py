"""
Configuración y constantes para la interfaz gráfica
"""
import pygame

# Inicializar pygame
pygame.init()

# Dimensiones de ventana
ANCHO_VENTANA = 1200
ALTO_VENTANA = 700

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE_CESPED = (34, 139, 34)
VERDE_OSCURO = (0, 100, 0)
AZUL = (0, 122, 204)
AZUL_OSCURO = (0, 76, 153)
ROJO = (220, 20, 60)
AMARILLO = (255, 215, 0)
GRIS = (128, 128, 128)
GRIS_CLARO = (200, 200, 200)
VERDE_BOTON = (46, 204, 113)
VERDE_BOTON_HOVER = (39, 174, 96)
NARANJA = (230, 126, 34)
MORADO = (155, 89, 182)

# Fuentes
FUENTE_TITULO = pygame.font.Font(None, 72)
FUENTE_SUBTITULO = pygame.font.Font(None, 48)
FUENTE_NORMAL = pygame.font.Font(None, 36)
FUENTE_PEQUEÑA = pygame.font.Font(None, 28)
FUENTE_MINI = pygame.font.Font(None, 20)

# FPS
FPS = 60

# Posiciones de la portería (para el juego)
PORTERIA_X = ANCHO_VENTANA // 2 - 200
PORTERIA_Y = 100
PORTERIA_ANCHO = 400
PORTERIA_ALTO = 250

# Posición del balón inicial
BALON_X = ANCHO_VENTANA // 2
BALON_Y = ALTO_VENTANA - 150
BALON_RADIO = 20

# Zonas de la portería (9 zonas: 3x3)
ZONA_ANCHO = PORTERIA_ANCHO // 3
ZONA_ALTO = PORTERIA_ALTO // 3

# Estados del juego
ESTADO_MENU = "menu"
ESTADO_JUEGO = "juego"
ESTADO_ESTADISTICAS = "estadisticas"
ESTADO_CONFIGURACION = "configuracion"

# Configuración de niveles
NIVELES_INFO = {
    'facil': {
        'nombre': 'Fácil',
        'color': VERDE_BOTON,
        'descripcion': 'Portero novato'
    },
    'medio': {
        'nombre': 'Medio',
        'color': NARANJA,
        'descripcion': 'Portero experimentado'
    },
    'dificil': {
        'nombre': 'Difícil',
        'color': ROJO,
        'descripcion': 'Portero maestro con IA'
    }
}

# Configuración de modos
MODOS_INFO = {
    'practica': {
        'nombre': 'Práctica',
        'descripcion': 'Penales ilimitados'
    },
    'torneo': {
        'nombre': 'Torneo',
        'descripcion': 'Serie de penales'
    },
    'supervivencia': {
        'nombre': 'Supervivencia',
        'descripcion': 'Hasta que falles'
    }
}