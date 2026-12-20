'Contar los planteles'
'Cuál fue el plantel que más recaudó impuestos en el año 2024'
'Identificar cual fue el hidrocarburo que mas recaudó impuestos en el año 2024'



from datos import preparar_datos


# ==========================================
# 1. RESUMEN GENERAL
# ==========================================

def resumen(datos):

    if datos.empty:
        return {
            'registros': 0,
            'planteles': 0,
            'impuesto_recaudado': 0
        }

    registros = len(datos)

    # Contar los diferentes planteles
    lista_plantel = []

    for nombre in datos["Plantel"]:
        if nombre not in lista_plantel:
            lista_plantel.append(nombre)

    planteles = len(lista_plantel)

    # Sumar todos los impuestos
    impuesto_recaudado = datos["Impuesto recaudado"].sum()

    return {
        'registros': registros,
        'planteles': planteles,
        'impuesto_recaudado': impuesto_recaudado
    }


# ==========================================
# 2. RECAUDACIÓN DE IMPUESTOS POR PLANTEL
# ==========================================

def recaudacion_planteles(datos):

    lista_plantel = []

    # Guardar planteles sin repetir
    for nombre in datos["Plantel"]:
        if nombre not in lista_plantel:
            lista_plantel.append(nombre)

    mayor_recaudacion = None
    plantel_mayor = ""

    # Calcular los impuestos por plantel
    for nombre in lista_plantel:

        filtro = datos[datos["Plantel"] == nombre]

        impuesto = filtro["Impuesto recaudado"].sum()

        print("Plantel:", nombre)
        print("Impuesto recaudado:", f"{impuesto:,.2f}")
        print("-----------------------------")

        # Identificar el plantel que más recaudó
        if mayor_recaudacion is None or impuesto > mayor_recaudacion:

            mayor_recaudacion = impuesto
            plantel_mayor = nombre

    return plantel_mayor, mayor_recaudacion


# ==========================================
# 3. RECAUDACIÓN POR TIPO DE HIDROCARBURO
# ==========================================

def recaudacion_hidrocarburos(datos):

    lista_hidrocarburos = []

    # Guardar los tipos de hidrocarburos sin repetir
    for nombre in datos["tipo"]:
        if nombre not in lista_hidrocarburos:
            lista_hidrocarburos.append(nombre)

    mayor_recaudacion = None
    hidrocarburo_mayor = ""

    # Calcular los impuestos por hidrocarburo
    for nombre in lista_hidrocarburos:

        filtro = datos[datos["tipo"] == nombre]

        impuesto = filtro["Impuesto recaudado"].sum()

        print("Hidrocarburo:", nombre)
        print("Impuesto recaudado:", f"{impuesto:,.2f}")
        print("-----------------------------")

        # Identificar cuál recaudó más impuestos
        if mayor_recaudacion is None or impuesto > mayor_recaudacion:

            mayor_recaudacion = impuesto
            hidrocarburo_mayor = nombre

    return hidrocarburo_mayor, mayor_recaudacion


# ==========================================
# 4. PRUEBAS DEL MÓDULO
# ==========================================

if __name__ == "__main__":

    df = preparar_datos()

    if df is not None and not df.empty:

        # RESUMEN GENERAL
        print("\n========== RESUMEN GENERAL ==========")

        resultado = resumen(df)

        print("Cantidad de registros:", resultado["registros"])
        print("Cantidad de planteles:", resultado["planteles"])
        print(
            "Total de impuestos recaudados:",
            f'{resultado["impuesto_recaudado"]:,.2f}'
        )

        # RECAUDACIÓN POR PLANTEL
        print("\n========== RECAUDACIÓN POR PLANTEL ==========")

        resultado_plantel = recaudacion_planteles(df)

        print("\nPLANTEL CON MAYOR RECAUDACIÓN")
        print("Plantel:", resultado_plantel[0])
        print("Total recaudado:", f"{resultado_plantel[1]:,.2f}")

        # RECAUDACIÓN POR HIDROCARBURO
        print("\n========== RECAUDACIÓN POR HIDROCARBURO ==========")

        resultado_hidrocarburo = recaudacion_hidrocarburos(df)

        print("\nHIDROCARBURO CON MAYOR RECAUDACIÓN")
        print("Hidrocarburo:", resultado_hidrocarburo[0])
        print("Total recaudado:", f"{resultado_hidrocarburo[1]:,.2f}")

    else:
        print("No se encontraron datos para analizar.")