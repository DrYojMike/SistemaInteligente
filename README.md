# Sistema Inteligente de Rutas (SIR) – TransMilenio y SITP

## 1. Descripción del proyecto

El **Sistema Inteligente de Rutas (SIR)** es una aplicación desarrollada en Python que permite encontrar rutas óptimas entre diferentes estaciones del sistema de transporte público de Bogotá, tomando como referencia TransMilenio y el SITP.

El sistema utiliza un algoritmo de búsqueda de caminos de costo mínimo para determinar una ruta entre una estación de origen y una estación de destino, teniendo en cuenta los tiempos estimados de desplazamiento y el estado de las conexiones disponibles.

Además, incorpora un conjunto de reglas lógicas que permiten validar las estaciones y las conexiones antes de utilizarlas durante el proceso de búsqueda.

## 2. Objetivo general

Desarrollar un sistema inteligente basado en reglas lógicas y estrategias de búsqueda que permita encontrar la mejor ruta entre dos estaciones del sistema de transporte público, minimizando el tiempo estimado de desplazamiento.

## 3. Tecnologías utilizadas

- **Python 3:** lenguaje de programación utilizado para desarrollar el sistema.
- **Heap Queue (`heapq`):** estructura de datos utilizada para administrar la cola de prioridad.
- **Algoritmo de Dijkstra:** estrategia de búsqueda utilizada para encontrar la ruta de menor costo.
- **Programación modular:** separación de los datos, las reglas, la búsqueda y la ejecución principal.

## 4. Funcionamiento del sistema

El sistema solicita al usuario una estación de origen y una estación de destino. Posteriormente, realiza las siguientes operaciones:

1. Verifica que las estaciones ingresadas existan en la base de conocimiento.
2. Consulta las conexiones disponibles desde la estación de origen.
3. Valida que cada conexión esté activa y tenga un tiempo de desplazamiento válido.
4. Calcula los tiempos acumulados de las posibles rutas.
5. Selecciona la ruta que tenga el menor tiempo total.
6. Presenta el recorrido, el tiempo estimado de cada tramo y el tiempo acumulado.

## 5. Algoritmo de búsqueda

El proyecto implementa el algoritmo **Dijkstra**, que permite encontrar el camino de menor costo en un grafo con pesos no negativos.

En este sistema:

- Cada estación representa un nodo.
- Cada conexión entre estaciones representa una arista.
- El tiempo de desplazamiento representa el peso de cada conexión.
- Las conexiones inactivas son descartadas durante la búsqueda.

Se utiliza una cola de prioridad mediante la librería `heapq` de Python para procesar primero las estaciones con menor tiempo acumulado.

**Nota:** aunque el proyecto aborda estrategias de búsqueda inteligente, la implementación actual utiliza Dijkstra y no A*. Dijkstra encuentra la ruta de menor costo sin necesitar una función heurística.

## 6. Reglas lógicas

El sistema cuenta con un motor de reglas encargado de validar las condiciones necesarias para realizar la búsqueda.

| Regla | Descripción |
|---|---|
| Existencia de estación | Comprueba que la estación ingresada esté registrada. |
| Conexión válida | Verifica que el destino exista, que la conexión esté activa y que el tiempo sea positivo. |
| Destino alcanzado | Comprueba si la estación actual corresponde al destino solicitado. |
| Estación no visitada | Evita repetir estaciones dentro de un mismo recorrido. |

Estas reglas permiten que el algoritmo trabaje únicamente con conexiones válidas.

## 7. Estructura del proyecto

```text
SIR/
│
├── data.py
├── reglas.py
├── busqueda.py
├── main.py
└── README.md
```

### Descripción de los archivos

- **data.py:** contiene las estaciones y las conexiones entre ellas, incluyendo el tiempo estimado y el estado de cada conexión.
- **reglas.py:** contiene las reglas lógicas utilizadas para validar estaciones y conexiones.
- **busqueda.py:** implementa el algoritmo de Dijkstra y construye la ruta óptima.
- **main.py:** permite la interacción con el usuario y presenta los resultados de la búsqueda.
- **README.md:** contiene la documentación general del proyecto.

## 8. Instalación y ejecución

### Requisitos previos

- Tener instalado Python 3.
- Tener Git instalado (opcional, para clonar el repositorio).

### Paso 1. Clonar el repositorio

```bash
git https://github.com/DrYojMike/SistemaInteligente.git
```

### Paso 2. Ingresar a la carpeta

```bash
cd SIR
```

### Paso 3. Ejecutar el sistema

```bash
python main.py
```

En algunos sistemas también puede ser necesario ejecutar:

```bash
python3 main.py
```

**Importante:** el proyecto no requiere instalar dependencias externas, ya que utiliza módulos incluidos en la biblioteca estándar de Python.

## 9. Ejemplo de ejecución

El usuario puede seleccionar estaciones como:

- Portal Norte
- Portal Sur
- Héroes
- Calle 72
- Museo Nacional
- Portal 80
- Calle 100
- Calle 85
- Avenida Jiménez
- Ricaurte
- Las Aguas
- Universidades

Ejemplo de búsqueda:

```text
Ingrese la estación de origen: Portal Norte
Ingrese la estación de destino: Universidades
```

Resultado esperado con los tiempos de ejemplo configurados:

```text
RUTA ÓPTIMA ENCONTRADA

TRAMO 1
  Origen: Portal Norte
  Destino: Calle 100
  Tiempo de desplazamiento: 8 minutos
  Tiempo acumulado: 8 minutos

TRAMO 2
  Origen: Calle 100
  Destino: Calle 85
  Tiempo de desplazamiento: 5 minutos
  Tiempo acumulado: 13 minutos

TRAMO 3
  Origen: Calle 85
  Destino: Calle 72
  Tiempo de desplazamiento: 7 minutos
  Tiempo acumulado: 20 minutos

TRAMO 4
  Origen: Calle 72
  Destino: Las Aguas
  Tiempo de desplazamiento: 10 minutos
  Tiempo acumulado: 30 minutos

TRAMO 5
  Origen: Las Aguas
  Destino: Universidades
  Tiempo de desplazamiento: 4 minutos
  Tiempo acumulado: 34 minutos

RESUMEN DEL RECORRIDO
Estación inicial: Portal Norte
Estación final: Universidades
Cantidad de estaciones visitadas: 6
Cantidad de desplazamientos: 5
Tiempo total estimado: 34 minutos
```

## 10. Consideraciones

- Los tiempos de desplazamiento utilizados son valores simulados para demostrar el funcionamiento del algoritmo.
- Las estaciones y conexiones conforman una base de conocimiento de prueba.
- Las conexiones inactivas no son consideradas durante la búsqueda.
- El sistema calcula el recorrido de menor tiempo con base en los datos registrados, no en información de tráfico o disponibilidad en tiempo real.

## 11. Autores

**Proyecto académico:** Sistema Inteligente de Rutas (SIR).

**Programa:** Ingeniería en Ciencia de Datos.

**Asignatura:** Inteligencia Artificial.

**Institución:** Universidad Iberoamericana.

---

*Este proyecto tiene fines académicos y busca aplicar conceptos de inteligencia artificial, representación del conocimiento, reglas lógicas y algoritmos de búsqueda en un escenario relacionado con el transporte público.*