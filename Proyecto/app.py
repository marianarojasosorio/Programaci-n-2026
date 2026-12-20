"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo (Escribir mes)
            3. Ver gráfico 
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if _ _name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app


"""

# Escriba TODO su código debajo de esta línea
import matplotlib.pyplot as plt
from datos import preparar_datos
from graficos import graficar_tendencias
from Analisis import resumen, recaudacion_planteles,recaudacion_productos

meses= [  'Enero','Febrero', 'Marzo', 'Abril','Mayo','Junio', 'Julio', 'Agosto', 'Septiembre','Octubre'
        ]

def mostrar_menu():

    print(" ANALISIS DE RECOLECCIÓN DE IMPUESTO POR HIDOCARBUROS ENERO - OCTUBRE 2024")
    print("1. Resumen general")
    print("2. Ver un periodo")
    print("3. Generar grafico")
    print("0. Salir")

def main():

    datos = preparar_datos()

    if datos is None:
        print("No se pudieron cargar los datos. El programa finalizara.")
        return
    opcion = ""

    # Repetir el menu hasta seleccionar salir
    while opcion != "0":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        # Opción 1: Resumen general
        if opcion == "1":
            resultado = resumen(datos)
            print("\nRESUMEN GENERAL")
            print("Registros:", resultado["registros"])
            print("Planteles:", resultado["plantel"])
            
        # Opción 2: Planel record de enero a octubre 2024
        elif opcion == "2":
            minimo = int(datos["Año"].min())
            maximo = int(datos["Año"].max())
            anio = pedir_anio(minimo, maximo)
            resultado = planta_record(datos, anio)

            if resultado is None:
                print("No hay datos para ese año.")

            else:
                energia_gwh = a_gwh(resultado[1])
                print("\nPLANTA CON MAYOR PRODUCCION")
                print("Año:", anio)
                print("Planta:", resultado[0])
                print("Energia:", energia_gwh, "GWh")

        # Opción 3: Generar grafico
        elif opcion == "3":
            fuente = input("Ingrese una fuente (Enter para todas): ")
            fuente = fuente.strip()

            if fuente == "":
                fuente = None

            graficar_por_anio(datos, "grafico_anios.png", fuente)
            print("Grafico guardado como grafico_anios.png")

        # Opción 0: Salir
        elif opcion == "0":
            print("\nGracias por utilizar el programa.")

        # Opción inválida
        else:
            print("\nOpción no válida. Intente nuevamente.")

# EJECUTAR PROGRAMA
if __name__ == "__main__":
    main()