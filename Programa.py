# main.py
# Autor: Gianella Alexandra Ramos Ticahuanca
# Descripción: Programa interactivo para consultar la documentación del proyecto "Tienda Aurelion".

# --- Bloques de Texto de la Documentación ---
# Usare los strings multilínea para almacenar la información de cada sección.

TEXTO_TEMA = """
### 1. Tema, Problema y Solución ###

Tema:
Análisis de datos de ventas de la "Tienda Aurelion" para identificar patrones y oportunidades de mejora.

Problema:
La gerencia tiene una visibilidad limitada sobre el rendimiento de productos, el comportamiento de clientes y la eficiencia operativa. Además, se han detectado graves inconsistencias en la calidad de los datos, como la incorrecta categorización de productos.

Solución Propuesta:
Desarrollar un análisis de datos completo, comenzando con la limpieza de datos y la creación de un programa interactivo (este mismo) para centralizar la documentación del proyecto. Fases futuras incluirán un Análisis Exploratorio de Datos (EDA) y la creación de un dashboard.
"""

TEXTO_DATASET = """
### 2. Análisis del Dataset de Referencia ###

Fuente:
Cuatro archivos CSV: clientes.csv, productos.csv, ventas.csv, detalle_ventas.csv.

Estructura y Escala:
- clientes.csv: Contiene datos nominales (ID, nombre, ciudad) y de intervalo (fecha_alta).
- productos.csv: Contiene datos nominales (ID, nombre, categoría) y de razón (precio_unitario).
- ventas.csv: Contiene datos nominales (ID, id_cliente, medio_pago) y de intervalo (fecha).
- detalle_ventas.csv: Contiene datos nominales (IDs) y de razón (cantidad, importe).

Nota importante: La columna 'categoria' en productos.csv requiere una limpieza exhaustiva.
"""

TEXTO_DESARROLLO = """
### 3. Desarrollo del Programa Interactivo ###

Pasos Lógicos:
1. Iniciar y mostrar bienvenida.
2. Presentar un menú de opciones claro.
3. Capturar y validar la entrada del usuario.
4. Mostrar la sección de la documentación solicitada.
5. Permitir al usuario consultar otra sección o salir.

Pseudocódigo y Diagrama de Flujo:
Se ha diseñado un algoritmo basado en un bucle principal que gestiona la navegación del usuario. El diagrama de flujo correspondiente utiliza óvalos para el inicio/fin, rectángulos para procesos, paralelogramos para entradas y rombos para decisiones, asegurando una representación visual clara del flujo del programa.
"""

TEXTO_COPILOT = """
### 4. Sugerencias y Mejoras Aplicadas con Copilot ###

Uso de GitHub Copilot como asistente de desarrollo.

Sugerencia Aceptada:
- Prompt: "Crear una función de menú robusta con validación de entrada".
- Resultado: Copilot generó una función con manejo de errores (try-except) que previene caídas del programa, cumpliendo el criterio de "sin errores de ejecución".

Sugerencia Descartada:
- Prompt: "Mostrar un resumen del dataset".
- Resultado: Copilot sugirió importar Pandas y cargar el CSV.
- Justificación: Se descartó para mantener el programa enfocado en su objetivo principal (ser un visor de documentación) y no añadir complejidad innecesaria (dependencias externas) en esta primera fase.
"""

def mostrar_menu():
    """Muestra el menú principal y gestiona la entrada del usuario."""
    while True:
        print("\n" + "="*50)
        print("   Documentación del Proyecto: Tienda Aurelion")
        print("="*50)
        print("1. Ver Tema, Problema y Solución")
        print("2. Ver Análisis del Dataset")
        print("3. Ver Desarrollo del Programa (Pasos, Pseudocódigo)")
        print("4. Ver Interacción con Copilot")
        print("5. Salir")
        print("-"*50)

        opcion = input("Por favor, seleccione una opción (1-5): ")

        if opcion in ["1", "2", "3", "4", "5"]:
            return opcion
        else:
            print("\n¡Error! Opción no válida. Por favor, ingrese un número del 1 al 5.")


def main():
    """Función principal que ejecuta el programa interactivo."""
    print("¡Bienvenido al sistema de documentación del Proyecto Aurelion!")

    while True:
        opcion_elegida = mostrar_menu()

        if opcion_elegida == "1":
            print(TEXTO_TEMA)
        elif opcion_elegida == "2":
            print(TEXTO_DATASET)
        elif opcion_elegida == "3":
            print(TEXTO_DESARROLLO)
        elif opcion_elegida == "4":
            print(TEXTO_COPILOT)
        elif opcion_elegida == "5":
            print("\nGracias por consultar la documentación. ¡Hasta luego!")
            break
        
        input("\nPresione Enter para volver al menú...")


if __name__ == "__main__":
    main()