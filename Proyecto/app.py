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
            2. Ver un resumen por periodo (Escribir mes)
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
    print("2. Ver un resumen por periodo")
    print("3. Generar grafico")
    print("0. Salir")

def main():

    datos = preparar_datos()

    if datos is None:
        print("No se pudieron cargar los datos. El programa finalizara.")
        return

    # Repetir el menu hasta seleccionar salir
    while True:
        mostrar_menu()

        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("\nDebe escribir un número. Intente nuevamente.")
            continue

        # Opción 1: Resumen general
        if opcion == 1:
            resultado = resumen(datos)
            print("\nRESUMEN GENERAL")
            print("Registros:", resultado["registros"])
            print("Planteles:", resultado["planteles"])
            print(
                "Impuesto recaudado en CRC de Enero a Octubre del 2024:",
                f'{resultado["impuesto_recaudado"]:,.2f}',
            )

        # Opción 2: Ver un resumen por un periodo (de enero a octubre 2024)
        elif opcion == 2:
            print("\nMeses disponibles:")
            for mes in meses:
                print(mes)
            mes_elegido = input("Ingrese el mes: ").strip().capitalize()

            if mes_elegido in meses:
                filtro = datos[
                    datos["Mes"].astype(str).str.strip().str.lower()
                    == mes_elegido.lower()
                ]

                if filtro.empty:
                    print("No se encontraron datos para ese mes.")
                else:
                    print("\nMES:", mes_elegido)
                    print("\nRECAUDACIÓN DE IMPUESTOS POR PLANTEL")
                    recaudacion_planteles(filtro)
                    impuesto_total = filtro["Impuesto recaudado"].sum()
                    print(
                        "\nTOTAL DE IMPUESTOS RECAUDADOS EN EL MES:",
                        f"{impuesto_total:,.2f}"
                    )
            else:
                print("El mes ingresado no es válido.")

        elif opcion == 3:
            grafico = graficar_tendencias(datos)
            grafico.figure.savefig("Grafico tendencias enero - octubre 2024.png")
            plt.show()

        # Opción 0: Salir
        elif opcion == 0:
            print("\nGracias por utilizar el programa.")

        # Opción inválida
        else:
            print("\nOpción no válida. Intente nuevamente.")

# EJECUTAR PROGRAMA
if __name__ == "__main__":
    main()