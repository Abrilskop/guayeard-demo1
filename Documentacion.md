# Proyecto: Análisis Exploratorio y Estratégico para la Tienda Aurelion

**Versión 1.0 - Demo Asincrónica 1**
**Autor:** Gianella Alexandra Ramos Ticahuanca

---

### 1. Tema, Problema y Solución

**Tema:**
Análisis de datos de ventas de la "Tienda Aurelion" para identificar patrones de comportamiento del cliente, evaluar el rendimiento de los productos y detectar oportunidades de mejora de negocio.

**Problema:**
Actualmente, la gerencia de la Tienda Aurelion opera con una visibilidad limitada sobre sus operaciones. Se enfrentan a una serie de interrogantes clave que no pueden responder con los datos en su estado actual:
*   **Rendimiento de Productos:** ¿Cuáles son nuestros productos más y menos vendidos? ¿Qué categorías de productos generan más ingresos?
*   **Comportamiento del Cliente:** ¿Quiénes son nuestros clientes más valiosos (Top Clientes)? ¿Con qué frecuencia compran? ¿De qué ciudades provienen la mayoría de nuestras ventas?
*   **Eficiencia Operativa:** ¿Cuáles son los medios de pago más utilizados? ¿Existen patrones de venta según la fecha (mes, día de la semana)?
*   **Calidad de Datos:** Se ha detectado una inconsistencia crítica en la categorización de productos (ej. bebidas clasificadas como "Limpieza"), lo que impide un análisis de categorías fiable y conduce a decisiones de negocio erróneas.

**Solución Propuesta:**
Se propone el desarrollo de un programa interactivo en Python que sirva como punto de acceso centralizado a toda la documentación y planificación del proyecto. Esta primera entrega sienta las bases para un análisis de datos completo que, en fases posteriores, permitirá:
1.  **Limpiar y validar** la base de datos, con especial foco en la corrección de categorías de productos.
2.  **Realizar un Análisis Exploratorio de Datos (EDA)** para responder a las preguntas de negocio planteadas.
3.  **Desarrollar un dashboard interactivo** (en futuras fases del proyecto) que visualice los KPIs más importantes para la toma de decisiones gerenciales.

---

### 2. Análisis del Dataset de Referencia

**Fuente:**
Los datos son proporcionados en cuatro archivos CSV (`clientes.csv`, `productos.csv`, `ventas.csv`, `detalle_ventas.csv`), que representan una exportación de la base de datos transaccional de la tienda.

**Definición y Estructura:**
Los datasets se estructuran de la siguiente manera para modelar la operativa de la tienda:

*   **`clientes.csv`**: Catálogo de clientes con sus datos demográficos.
*   **`productos.csv`**: Catálogo de productos con su precio y categoría.
*   **`ventas.csv`**: Registro maestro de cada transacción (quién, cuándo y cómo pagó).
*   **`detalle_ventas.csv`**: Desglose de los productos comprados en cada transacción.

**Estructura Detallada, Tipos y Escala (Según Clase 2):**

| Dataset            | Columna          | Tipo de Dato (Python/Pandas) | Descripción                             | Escala de Medición |
| ------------------ | ---------------- | ---------------------------- | --------------------------------------- | ------------------ |
| **clientes.csv**   | `id_cliente`     | `int64`                      | Identificador único del cliente.        | Nominal            |
|                    | `nombre_cliente` | `object` (string)            | Nombre del cliente.                     | Nominal            |
|                    | `email`          | `object` (string)            | Email de contacto.                      | Nominal            |
|                    | `ciudad`         | `object` (string)            | Ciudad de residencia.                   | Nominal            |
|                    | `fecha_alta`     | `datetime64`                 | Fecha de registro del cliente.          | De Intervalo       |
| **productos.csv**  | `id_producto`    | `int64`                      | Identificador único del producto.       | Nominal            |
|                    | `nombre_producto`| `object` (string)            | Nombre del producto.                    | Nominal            |
|                    | `categoria`      | `object` (string)            | Categoría del producto.                 | Nominal            |
|                    | `precio_unitario`| `int64`                      | Precio de venta por unidad.             | De Razón           |
| **ventas.csv**     | `id_venta`       | `int64`                      | Identificador único de la venta.        | Nominal            |
|                    | `fecha`          | `datetime64`                 | Fecha de la transacción.                | De Intervalo       |
|                    | `id_cliente`     | `int64`                      | Clave foránea del cliente.              | Nominal            |
|                    | `medio_pago`     | `object` (string)            | Método de pago utilizado.               | Nominal            |
| **detalle_ventas.csv** | `id_venta`   | `int64`                      | Clave foránea de la venta.              | Nominal            |
|                    | `id_producto`    | `int64`                      | Clave foránea del producto.             | Nominal            |
|                    | `cantidad`       | `int64`                      | Unidades vendidas.                      | De Razón           |
|                    | `importe`        | `int64`                      | Monto total del item (cant * precio).   | De Razón           |

---

### 3. Desarrollo del Programa Interactivo

**Información y Pasos Lógicos:**
El programa en Python (`main.py`) está diseñado para ser una consola interactiva que permite al usuario consultar las diferentes secciones de esta documentación. Los pasos lógicos para su funcionamiento son:
1.  **Inicio:** Mostrar un mensaje de bienvenida al usuario.
2.  **Menú Principal:** Presentar un menú numerado con las secciones de la documentación (Tema/Problema/Solución, Análisis de Datasets, etc.).
3.  **Entrada del Usuario:** Solicitar al usuario que elija una opción.
4.  **Validación:** Verificar que la opción ingresada sea válida. Si no lo es, mostrar un mensaje de error y volver al menú.
5.  **Visualización:** Mostrar en pantalla el contenido de la sección seleccionada.
6.  **Continuación:** Preguntar al usuario si desea ver otra sección o salir del programa.
7.  **Fin:** Terminar la ejecución si el usuario decide salir.

**Pseudocódigo:**

```pseudocode
INICIO
  MIENTRAS verdadero HACER
    MOSTRAR "--- Menú de Documentación del Proyecto Aurelion ---"
    MOSTRAR "1. Ver Tema, Problema y Solución"
    MOSTRAR "2. Ver Análisis del Dataset"
    MOSTRAR "3. Ver Pasos, Pseudocódigo y Diagrama"
    MOSTRAR "4. Ver Interacción con Copilot"
    MOSTRAR "5. Salir"

    LEER opcion_usuario

    SI opcion_usuario == "1" ENTONCES
      MOSTRAR contenido_seccion_1
    SINO SI opcion_usuario == "2" ENTONCES
      MOSTRAR contenido_seccion_2
    SINO SI opcion_usuario == "3" ENTONCES
      MOSTRAR contenido_seccion_3
    SINO SI opcion_usuario == "4" ENTONCES
      MOSTRAR contenido_seccion_4
    SINO SI opcion_usuario == "5" ENTONCES
      MOSTRAR "Gracias por consultar la documentación. ¡Hasta luego!"
      SALIR DEL BUCLE
    SINO
      MOSTRAR "Opción no válida. Por favor, intente de nuevo."
    FIN SI

    MOSTRAR "\nPresione Enter para continuar..."
    ESPERAR
  FIN MIENTRAS
FIN
```
**Diagrama de Flujo:**
*(Se describe la estructura del diagrama que representa el pseudocódigo)*

```mermaid
flowchart TD
    A([Inicio del Programa])
    B[Mostrar Menú de Opciones]
    C[/Leer opcion_usuario/]
    D{¿opcion_usuario es '1'?}
    E[Mostrar Sección 1]
    F{¿opcion_usuario es '2'?}
    G[Mostrar Sección 2]
    H{¿opcion_usuario es '3'?}
    I[Mostrar Sección 3]
    J{¿opcion_usuario es '4'?}
    K[Mostrar Sección 4]
    L{¿opcion_usuario es '5'?}
    M([Fin del Programa])
    N[Mostrar Mensaje de Error]

    A --> B --> C --> D
    D -->|Sí| E --> B
    D -->|No| F
    F -->|Sí| G --> B
    F -->|No| H
    H -->|Sí| I --> B
    H -->|No| J
    J -->|Sí| K --> B
    J -->|No| L
    L -->|Sí| M
    L -->|No| N --> B
```
---

### 4. Sugerencias y Mejoras Aplicadas con Copilot

Se utilizó GitHub Copilot como asistente de programación para mejorar la calidad y eficiencia del código en `main.py`.

**Sugerencia Aceptada 1: Creación de un menú interactivo robusto.**
*   **Prompt a Copilot:** `"# Crea una función en Python que muestre un menú de opciones y solicite una entrada al usuario. La función debe validar que la entrada sea un número entero y esté dentro de un rango válido de opciones. Si no es válido, debe volver a pedirlo."`
*   **Sugerencia de Copilot:** Generó una función que utilizaba un bucle `while True`, un bloque `try-except` para manejar `ValueError` si la entrada no era un número, y un `if` para verificar el rango.
*   **Justificación:** Se aceptó porque es una solución estándar, robusta y limpia. El manejo de errores evita que el programa se caiga por entradas incorrectas, cumpliendo el criterio de "sin errores de ejecución".

**Sugerencia Descartada 1: Carga de datos con Pandas.**
*   **Prompt a Copilot:** `"# Dentro de la opción de menú para ver el análisis del dataset, muestra un resumen de los datos."`
*   **Sugerencia de Copilot:** Sugirió importar la librería Pandas, cargar el archivo `clientes.csv` con `pd.read_csv()` y mostrar las primeras 5 filas con `.head()`.
*   **Justificación:** Se descartó porque el objetivo de este programa es **presentar la documentación estática** del proyecto, no realizar un análisis de datos en tiempo real. Cargar librerías y archivos externos está fuera del alcance de esta primera demo y complicaría innecesariamente el programa interactivo. La información del dataset se presenta como texto predefinido. Esto demuestra una clara comprensión del alcance del entregable.
