"""
main.py - Punto de entrada principal del juego
Ejecuta este archivo para iniciar el juego
"""
import pygame
import sys
from view.config import *
from view.ventana_menu import VentanaMenu
from view.ventana_juego import VentanaJuego
from controller.juego_controller import JuegoController

def main():
    """Función principal del juego"""
    # Inicializar Pygame
    pygame.init()
    
    # Crear ventana
    pantalla = pygame.display.set_mode((ANCHO_VENTANA, ALTO_VENTANA))
    pygame.display.set_caption("PENALES IA - Juego con Inteligencia Artificial")
    
    # Crear controlador
    controlador = JuegoController()
    
    # Estado inicial
    estado_actual = ESTADO_MENU
    
    # Bucle principal del juego
    ejecutando = True
    
    while ejecutando:
        if estado_actual == ESTADO_MENU:
            # Mostrar menú
            menu = VentanaMenu(pantalla)
            resultado = menu.ejecutar()
            
            if resultado is None:
                ejecutando = False
            elif resultado['accion'] == 'jugar':
                # Inicializar juego con la configuración
                exito = controlador.inicializar_juego(
                    nombre_jugador=resultado['nombre'],
                    nivel_portero=resultado['nivel'],
                    modo=resultado['modo'],
                    penales_totales=resultado['penales']
                )
                
                if exito:
                    print(f"✅ Juego iniciado:")
                    print(f"   Jugador: {resultado['nombre']}")
                    print(f"   Nivel: {resultado['nivel']}")
                    print(f"   Modo: {resultado['modo']}")
                    estado_actual = ESTADO_JUEGO
                else:
                    print("❌ Error al iniciar el juego")
            
            elif resultado['accion'] == 'estadisticas':
                estado_actual = ESTADO_ESTADISTICAS
        
        elif estado_actual == ESTADO_JUEGO:
            # Ventana del juego
            ventana_juego = VentanaJuego(pantalla, controlador)
            resultado_juego = ventana_juego.ejecutar()
            
            if resultado_juego == 'menu':
                estado_actual = ESTADO_MENU
            elif resultado_juego == 'salir':
                ejecutando = False
        
        elif estado_actual == ESTADO_ESTADISTICAS:
            # TODO: Aquí irán las estadísticas
            print("📊 Pantalla de estadísticas (próximamente)")
            
            # Por ahora, volver al menú
            estado_actual = ESTADO_MENU
    
    # Cerrar pygame
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    print("=" * 60)
    print("JUEGO DE PENALES CON INTELIGENCIA ARTIFICIAL")
    print("=" * 60)
    print("Proyecto Final - Programacion Orientada a Objetos")
    print("Arquitectura: MVC (Model-View-Controller)")
    print("IA: Porteros con diferentes niveles de dificultad")
    print("=" * 60)
    print()
    
    main()