# Juego de Penales con Inteligencia Artificial

## 1. Descripción general

### ¿Qué es el proyecto?

Un juego interactivo de penales de fútbol donde el jugador se enfrenta a porteros controlados por inteligencia artificial con diferentes niveles de dificultad. El proyecto implementa algoritmos de aprendizaje automático para que los porteros aprendan y predigan los patrones de tiro del jugador.

### ¿Qué problema resuelve?

- Proporciona una experiencia de juego entretenida y educativa sobre IA
- Demuestra la aplicación práctica de conceptos de Programación Orientada a Objetos (POO)
- Ilustra el patrón arquitectónico MVC (Modelo-Vista-Controlador)
- Permite experimentar con diferentes niveles de inteligencia artificial

### ¿Quiénes serían los usuarios típicos?

- Estudiantes de programación que quieren entender POO y MVC
- Entusiastas del fútbol y los videojuegos
- Personas interesadas en inteligencia artificial aplicada a juegos
- Desarrolladores que buscan ejemplos prácticos de arquitectura de software

## 2. Objetivos del proyecto

### Objetivo general

Desarrollar un juego de penales de fútbol que implemente los cuatro pilares de la Programación Orientada a Objetos y la arquitectura MVC, utilizando inteligencia artificial para crear oponentes con diferentes niveles de dificultad.

### Objetivos específicos

- Implementar porteros con IA que aprendan patrones de los tiros del jugador
- Crear una interfaz gráfica intuitiva y atractiva usando Pygame
- Aplicar correctamente el patrón MVC separando responsabilidades
- Demostrar el uso de los 4 pilares de POO en un proyecto real
- Generar estadísticas avanzadas del desempeño del jugador

## 3. Funcionalidades principales

- [x] **Sistema de tiro configurable**: El jugador selecciona dirección, altura y potencia
- [x] **Tres niveles de IA**:
  - Portero Básico: Movimiento aleatorio
  - Portero Intermedio: Analiza últimos 5 tiros
  - Portero Avanzado: Usa ML para detectar patrones complejos
- [x] **Tres modos de juego**:
  - Práctica: Penales ilimitados
  - Torneo: Serie definida de penales
  - Supervivencia: Hasta que falles
- [x] **Animaciones fluidas**: Trayectoria parabólica del balón y movimiento del portero
- [x] **Sistema de estadísticas**: Efectividad por zona, rachas, tendencias
- [x] **Interfaz gráfica atractiva**: Menús interactivos y controles intuitivos

## 4. Arquitectura del software (MVC + POO)

### 4.1 Diseño MVC

#### **Modelo (Model)**

El modelo contiene toda la lógica de negocio y las reglas del juego:

**Clases principales:**

- `Tiro`: Representa un tiro con dirección, altura, potencia y resultado
- `Jugador`: Maneja estadísticas, historial de tiros y efectividad
- `Portero` (abstracta): Define el contrato para todos los tipos de porteros
- `PorteroBasico`, `PorteroIntermedio`, `PorteroAvanzado`: Implementaciones concretas con diferentes niveles de IA
- `Partido`: Orquesta el juego, conecta jugador y portero, maneja modos de juego

**Responsabilidades:**

- Validar reglas del juego
- Calcular resultados (gol/atajada)
- Mantener el estado del partido
- Implementar algoritmos de predicción de la IA

**El modelo NO debe:**

- Conocer detalles de la interfaz gráfica
- Manejar eventos del mouse o teclado
- Dibujar en pantalla

#### **Vista (View)**

La vista maneja toda la presentación visual usando Pygame:

**Clases principales:**

- `VentanaMenu`: Pantalla de inicio con configuración del juego
- `VentanaJuego`: Pantalla principal con cancha, portería, controles
- `Boton`: Componente reutilizable para botones interactivos
- `config.py`: Constantes de colores, dimensiones, fuentes

**Responsabilidades:**

- Renderizar elementos gráficos
- Capturar eventos de usuario (clicks, teclado)
- Mostrar animaciones
- Presentar información de manera visual

**La vista NO debe:**

- Contener lógica de negocio
- Calcular resultados de tiros
- Decidir quién gana o pierde
- Acceder directamente a los datos del modelo

#### **Controlador (Controller)**

El controlador conecta la vista con el modelo:

**Clases principales:**

- `JuegoController`: Coordina el flujo del juego, ejecuta tiros, cambia configuraciones
- `EstadisticasController`: Genera análisis avanzados, heatmaps, tendencias

**Ejemplo de flujo:**

1. **Usuario hace click en "TIRAR"** (Vista)
2. **Vista notifica al Controlador** con dirección, altura, potencia
3. **Controlador llama a** `ejecutar_tiro()` del modelo
4. **Modelo procesa** el tiro, consulta IA del portero, determina resultado
5. **Controlador recibe** el resultado y lo pasa a la Vista
6. **Vista muestra** animación y resultado en pantalla

```python
# Ejemplo del flujo MVC en acción:

# VISTA captura el evento
if self.btn_tirar.manejar_evento(evento):
    # VISTA llama al CONTROLADOR
    fue_gol, info = self.controlador.ejecutar_tiro(
        self.direccion_seleccionada,
        self.altura_seleccionada,
        self.potencia
    )
    # VISTA usa el resultado para animar
    self.iniciar_animacion(fue_gol)

# CONTROLADOR procesa
def ejecutar_tiro(self, direccion, altura, potencia):
    # CONTROLADOR llama al MODELO
    return self.__partido.ejecutar_penal(direccion, altura, potencia)

# MODELO ejecuta la lógica
def ejecutar_penal(self, direccion, altura, potencia):
    tiro = self.__jugador.tirar_penal(direccion, altura, potencia)
    # IA del portero predice (POLIMORFISMO)
    fue_atajado = self.__portero.atajar(tiro, historial)
    return not fue_atajado, info_detallada
```

### 4.2 Aplicación de los pilares de POO

#### **Encapsulamiento**

Todos los atributos importantes están protegidos con doble guion bajo (`__`):

```python
class Jugador:
    def __init__(self, nombre: str):
        self.__nombre = nombre  # Atributo privado
        self.__goles = 0
        self.__fallos = 0
        self.__historial_tiros = []

    @property
    def nombre(self) -> str:
        return self.__nombre  # Acceso controlado mediante property

    @property
    def goles(self) -> int:
        return self.__goles  # Solo lectura, no se puede modificar directamente
```

**¿Por qué?** Evita que otras clases modifiquen datos críticos arbitrariamente. Solo se pueden cambiar mediante métodos específicos como `registrar_gol()`.

#### **Abstracción**

La clase `Portero` es abstracta y define el comportamiento base:

```python
from abc import ABC, abstractmethod

class Portero(ABC):
    @abstractmethod
    def predecir_tiro(self, historial: List[Tiro]) -> Tuple[str, str]:
        """
        Método abstracto que cada portero implementa diferente.
        Oculta los detalles de implementación de la IA.
        """
        pass
```

**¿Por qué?** Abstrae el concepto de "portero con IA" sin especificar cómo funciona internamente. Cada subclase implementa su propia estrategia.

#### **Herencia**

Jerarquía de clases de porteros:

```
Portero (abstracta)
├── PorteroBasico
├── PorteroIntermedio
└── PorteroAvanzado
```

```python
class PorteroBasico(Portero):
    def predecir_tiro(self, historial):
        # Implementación simple: random
        return random.choice(['izquierda', 'centro', 'derecha']), \
               random.choice(['arriba', 'medio', 'abajo'])

class PorteroIntermedio(Portero):
    def predecir_tiro(self, historial):
        # Implementación media: analiza últimos 5 tiros
        tiros_recientes = historial[-5:]
        direccion_comun = self._calcular_mas_frecuente(tiros_recientes)
        return direccion_comun, altura_predicha

class PorteroAvanzado(Portero):
    def predecir_tiro(self, historial):
        # Implementación avanzada: ML con sklearn
        return self._predecir_con_ml(historial)
```

**Beneficio:** Todos heredan `atajar()`, `obtener_estadisticas()` de la clase base, pero cada uno predice diferente.

#### **Polimorfismo**

El método `predecir_tiro()` se comporta diferente según el tipo de portero:

```python
# En la clase Partido:
def ejecutar_penal(self, direccion, altura, potencia):
    # POLIMORFISMO: no importa QUÉ tipo de portero sea
    # todos responden al mismo método pero con comportamiento diferente
    fue_atajado = self.__portero.atajar(tiro, historial)

# El método atajar() internamente llama a predecir_tiro():
class Portero:
    def atajar(self, tiro, historial):
        # Cada subclase ejecuta SU PROPIA versión de predecir_tiro()
        prediccion = self.predecir_tiro(historial)  # POLIMORFISMO
        return self._comparar_prediccion_con_tiro(prediccion, tiro)
```

**Ejemplo real del juego:**

```python
# El controlador puede cambiar el portero en cualquier momento:
partido.cambiar_portero(PorteroBasico())    # Fácil
partido.cambiar_portero(PorteroIntermedio()) # Medio
partido.cambiar_portero(PorteroAvanzado())   # Difícil

# El código funciona igual sin importar cuál sea:
resultado = partido.ejecutar_penal("izquierda", "arriba", 80)
```

## 5. Librerías de Python utilizadas

| Librería       | Versión | Uso en el proyecto                                                 |
| -------------- | ------- | ------------------------------------------------------------------ |
| `pygame`       | 2.6.1   | Interfaz gráfica, renderizado, eventos, animaciones                |
| `numpy`        | 1.26.4  | Cálculos numéricos para análisis estadístico y matrices            |
| `scikit-learn` | 1.4.2   | Machine Learning para el portero avanzado (predicción de patrones) |
| `matplotlib`   | 3.8.4   | Generación de gráficos y heatmaps de estadísticas                  |
| `pandas`       | 2.2.2   | Manejo y análisis de datos históricos de partidos                  |

### Detalles de uso:

**pygame**: Toda la capa de presentación visual

- Ventanas y renderizado
- Detección de eventos (clicks, teclado)
- Animaciones del balón y portero
- Fuentes y colores

**numpy**: Procesamiento de datos

- Arrays para heatmaps de zonas
- Cálculos de promedios y desviaciones estándar
- Operaciones matemáticas eficientes

**scikit-learn**: IA del portero avanzado

- Análisis de patrones de tiro
- Detección de tendencias
- Predicción basada en historial

**matplotlib**: Visualización de estadísticas

- Gráficos de efectividad por zona
- Heatmaps de zonas más utilizadas
- Tendencias de rendimiento

**pandas**: Gestión de datos

- DataFrames para historial de tiros
- Análisis temporal de rachas
- Exportación de estadísticas

## 6. Instalación y ejecución

### Requisitos previos

- Python 3.8 o superior
- pip o pip3

### Pasos de instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/usuario/juego-penales-ia.git
cd juego-penales-ia

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar el juego
cd src
python main.py
```

### Controles del juego

- **Click en botones**: Seleccionar dirección y altura
- **Flechas**: Ajustar potencia del tiro
- **Click en TIRAR**: Ejecutar el penal
- **ESC o botón MENÚ**: Volver al menú principal

## 7. Limitaciones y trabajo futuro

### Limitaciones actuales

- La pantalla de estadísticas avanzadas está en desarrollo
- No hay persistencia de datos entre sesiones
- El modo multijugador no está implementado
- Los sonidos y música no están incluidos
- El portero avanzado necesita más datos para entrenar el modelo ML
- Mejoras en las animaciones, sobre todo la del portero

### Trabajo futuro (v2.0)

- [ ] Agregar base de datos para guardar récords históricos
- [ ] Implementar modo multijugador local
- [ ] Añadir efectos de sonido y música de fondo
- [ ] Crear más tipos de porteros con diferentes personalidades
- [ ] Implementar sistema de logros y desbloqueos
- [ ] Agregar tutorial interactivo para nuevos jugadores
- [ ] Exportar estadísticas a PDF o Excel
- [ ] Modo "Entrenamiento IA" donde el jugador enseña al portero
- [ ] Mejorar animaciones

---

## Checklist de POO y MVC

### POO

- [x] Tenemos al menos 3 clases con responsabilidades claras (Jugador, Portero, Partido, etc.)
- [x] Explicamos en este README cómo usamos **encapsulamiento** (atributos privados con `__` y properties)
- [x] Explicamos en este README cómo usamos **abstracción** (clase abstracta `Portero` con método abstracto)
- [x] Explicamos qué **herencias** existen en el proyecto (`PorteroBasico`, `PorteroIntermedio`, `PorteroAvanzado` heredan de `Portero`)
- [x] Dimos al menos un ejemplo concreto de **polimorfismo** con código del proyecto (método `predecir_tiro()` que se comporta diferente en cada subclase)

### MVC

- [x] Tenemos al menos un módulo/carpeta `model` con clases de lógica de negocio
- [x] Tenemos un módulo/carpeta `view` para la interfaz (Pygame)
- [x] Tenemos un módulo/carpeta `controller` que conecta modelo y vista
- [x] La vista **no** accede directamente a los datos, lo hace a través del controlador
- [x] Documentamos en este README un diagrama o explicación sencilla del flujo MVC
- [x] Usamos al menos una librería externa de Python y explicamos para qué (Pygame, numpy, scikit-learn, etc.)

- **Cristian Rodriguez**
