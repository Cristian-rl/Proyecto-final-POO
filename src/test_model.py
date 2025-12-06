"""
Test del MODEL - Prueba todas las clases sin interfaz gráfica
Ejecuta esto para verificar que todo funciona correctamente
DEBE ESTAR EN LA CARPETA src/
"""
from model.jugador import Jugador
from model.portero_basico import PorteroBasico
from model.portero_intermedio import PorteroIntermedio
from model.portero_avanzado import PorteroAvanzado
from model.partido import Partido
import random

def separador():
    print("\n" + "="*60 + "\n")

def test_jugador():
    """Test de la clase Jugador"""
    print("🧪 TEST 1: Clase Jugador")
    separador()
    
    jugador = Jugador("Lionel")
    print(f"✅ Jugador creado: {jugador}")
    
    # Simular algunos tiros
    tiro1 = jugador.tirar_penal("izquierda", "arriba", 85)
    tiro1.fue_gol = True
    jugador.registrar_gol()
    print(f"⚽ Tiro 1: {tiro1}")
    
    tiro2 = jugador.tirar_penal("centro", "medio", 70)
    tiro2.fue_gol = False
    jugador.registrar_fallo()
    print(f"❌ Tiro 2: {tiro2}")
    
    print(f"\n📊 Estadísticas:\n{jugador.obtener_estadisticas()}")
    separador()

def test_porteros():
    """Test de las clases Portero (Polimorfismo)"""
    print("🧪 TEST 2: Polimorfismo de Porteros")
    separador()
    
    # Crear los 3 tipos de porteros (POLIMORFISMO)
    porteros = [
        PorteroBasico("Portero Novato"),
        PorteroIntermedio("Portero Pro"),
        PorteroAvanzado("Portero Leyenda")
    ]
    
    # Crear un jugador con historial
    jugador = Jugador("Cristiano")
    direcciones = ['izquierda', 'centro', 'derecha']
    alturas = ['arriba', 'medio', 'abajo']
    
    # Generar historial de 10 tiros
    for _ in range(10):
        jugador.tirar_penal(
            random.choice(direcciones),
            random.choice(alturas),
            random.randint(50, 95)
        )
    
    print(f"👤 Jugador con {len(jugador.historial_tiros)} tiros de historial\n")
    
    # Probar cada portero con el MISMO método (POLIMORFISMO)
    for portero in porteros:
        print(f"🧤 {portero.nombre} ({portero.nivel}):")
        
        # Cada portero predice diferente (POLIMORFISMO)
        prediccion = portero.predecir_tiro(jugador.historial_tiros)
        print(f"   Predicción: {prediccion[0]} - {prediccion[1]}")
        print(f"   {portero}")
        print()
    
    separador()

def test_partido_completo():
    """Test de un partido completo"""
    print("🧪 TEST 3: Partido Completo (Torneo)")
    separador()
    
    # Crear jugador y portero
    jugador = Jugador("Neymar")
    portero = PorteroIntermedio("Casillas")
    
    # Crear partido en modo torneo de 5 penales
    partido = Partido(jugador, portero, Partido.MODO_TORNEO, penales_totales=5)
    partido.iniciar_partido()
    
    print(f"🎮 {partido}\n")
    
    # Simular 5 penales
    direcciones = ['izquierda', 'centro', 'derecha']
    alturas = ['arriba', 'medio', 'abajo']
    
    for i in range(5):
        dir_elegida = random.choice(direcciones)
        alt_elegida = random.choice(alturas)
        pot_elegida = random.randint(60, 95)
        
        print(f"Penal {i+1}: Tiro a {dir_elegida}-{alt_elegida} con potencia {pot_elegida}")
        
        fue_gol, info = partido.ejecutar_penal(dir_elegida, alt_elegida, pot_elegida)
        
        if fue_gol:
            print(f"   ⚽ ¡GOL! Racha: {info['racha_actual']}")
        else:
            print(f"   🧤 ¡ATAJADO!")
        print()
    
    # Mostrar resultado final
    resultado = partido.obtener_resultado()
    print("\n📊 RESULTADO FINAL:")
    print(f"   Jugador: {resultado['jugador']['goles']} goles - {resultado['jugador']['fallos']} fallos")
    print(f"   Portero: {resultado['portero']['atajadas']} atajadas")
    print(f"   Mejor racha: {resultado['mejor_racha']}")
    print(f"   Ganador: {resultado['ganador']}")
    
    separador()

def test_cambio_portero():
    """Test de cambio de portero (Polimorfismo)"""
    print("🧪 TEST 4: Cambio de Portero (Polimorfismo)")
    separador()
    
    jugador = Jugador("Messi")
    portero_basico = PorteroBasico()
    
    # Iniciar con portero básico
    partido = Partido(jugador, portero_basico, Partido.MODO_PRACTICA)
    partido.iniciar_partido()
    
    print(f"🎮 Partido iniciado con {partido.portero.nombre}")
    
    # Hacer 3 penales
    for i in range(3):
        partido.ejecutar_penal("centro", "medio", 75)
    
    print(f"   Después de 3 penales: {partido.portero}")
    
    # Cambiar a portero avanzado (POLIMORFISMO - acepta cualquier tipo)
    portero_avanzado = PorteroAvanzado()
    partido.cambiar_portero(portero_avanzado)
    
    print(f"\n🔄 Portero cambiado a {partido.portero.nombre}")
    
    # Hacer 3 penales más
    for i in range(3):
        partido.ejecutar_penal("derecha", "arriba", 80)
    
    print(f"   Después de 3 penales más: {partido.portero}")
    
    separador()

def test_modo_supervivencia():
    """Test del modo supervivencia"""
    print("🧪 TEST 5: Modo Supervivencia")
    separador()
    
    jugador = Jugador("Ronaldinho")
    portero = PorteroBasico("Portero Fácil")
    
    partido = Partido(jugador, portero, Partido.MODO_SUPERVIVENCIA)
    partido.iniciar_partido()
    
    print("🎮 Modo: Supervivencia (termina al primer fallo)\n")
    
    contador = 0
    while partido.partido_activo:
        contador += 1
        # En supervivencia, intentamos tirar siempre al mismo lugar
        fue_gol, info = partido.ejecutar_penal("izquierda", "arriba", 85)
        
        if fue_gol:
            print(f"Penal {contador}: ⚽ GOL - Racha: {info['racha_actual']}")
        else:
            print(f"Penal {contador}: 🧤 ATAJADO - ¡Juego terminado!")
            break
        
        # Límite de seguridad
        if contador >= 20:
            print("(Límite alcanzado para el test)")
            break
    
    resultado = partido.obtener_resultado()
    print(f"\n📊 Racha final: {resultado['mejor_racha']} goles consecutivos")
    
    separador()

def main():
    """Ejecuta todos los tests"""
    print("\n" + "🎯 TESTS DEL MODEL - JUEGO DE PENALES CON IA ".center(60, "="))
    separador()
    
    try:
        test_jugador()
        test_porteros()
        test_partido_completo()
        test_cambio_portero()
        test_modo_supervivencia()
        
        print("✅ TODOS LOS TESTS COMPLETADOS EXITOSAMENTE")
        print("\n🎓 Conceptos de POO demostrados:")
        print("   1. ✅ Encapsulamiento: atributos privados con properties")
        print("   2. ✅ Abstracción: clase abstracta Portero con método abstracto")
        print("   3. ✅ Herencia: 3 clases heredan de Portero")
        print("   4. ✅ Polimorfismo: cada portero implementa predecir_tiro() diferente")
        print("\n🚀 El MODEL está listo. Ahora podemos crear el Controller y la View!")
        
    except Exception as e:
        print(f"\n❌ ERROR en los tests: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()