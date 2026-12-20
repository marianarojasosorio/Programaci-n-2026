'Contar los planteles'
'Cuál fue el plantel que más recaudó impuestos en el año 2024'
'Identificar cual fue el hidrocarburo que mas recaudó impuestos en el año 2024'



from datos import preparar_datos

#Resumen general
def resumen(datos):

    if datos.empty:
        return {
            'registros': 0,
            'planteles': 0,
            'impuesto_recaudado': 0
        }

    registros = len(datos)

    # Contar los planteles diferentes
    lista_plantel = []

    for nombre in datos["Plantel"]:
        if nombre not in lista_plantel:
            lista_plantel.append(nombre)

    planteles = len(lista_plantel)

# Sumar todos los impuestos recaudados
    impuesto_recaudado = datos["Impuesto recaudado"].sum()

    return {
        'registros': registros,
        'planteles': planteles,
        'impuesto_recaudado': impuesto_recaudado
    }


#Cual fue el plantel que más recaudó impuestos en de enero a octubre 2024

def recaudacion_planteles(datos):

    lista_plantel = []

    # Guardar planteles sin repetir
    for nombre in datos["Plantel"]:
        if nombre not in lista_plantel:
            lista_plantel.append(nombre)

    mayor_recaudacion = None
    plantel_mayor = ""

    # Calcular la recaudación por plantel
    for nombre in lista_plantel:

        filtro = datos[datos["Plantel"] == nombre]

        impuesto = filtro["Impuesto recaudado"].sum()

        print("Plantel:", nombre)
        print("Impuesto recaudado:", f"{impuesto:,.2f}")
        print("-----------------------------")

        # Identificar el plantel con mayor recaudación
        if mayor_recaudacion is None or impuesto > mayor_recaudacion:

            mayor_recaudacion = impuesto
            plantel_mayor = nombre

    return plantel_mayor, mayor_recaudacion

#Cual fue el hidrocarburo que más recaudó impuestos de enero a octubre del 2024

def recaudacion_productos(datos):

    lista_productos = []

    # Guardar productos sin repetir
    for nombre in datos["Producto"]:
        if nombre not in lista_productos:
            lista_productos.append(nombre)

    mayor_recaudacion = None
    producto_mayor = ""

    # Calcular la recaudación por producto
    for nombre in lista_productos:

        filtro = datos[datos["Producto"] == nombre]

        impuesto = filtro["Impuesto recaudado"].sum()

        print("Producto:", nombre)
        print("Impuesto recaudado:", f"{impuesto:,.2f}")
        print("-----------------------------")

        # Identificar el producto con mayor recaudación
        if mayor_recaudacion is None or impuesto > mayor_recaudacion:

            mayor_recaudacion = impuesto
            producto_mayor = nombre

    return producto_mayor, mayor_recaudacion


#Prueba

if __name__ == "__main__":

    df = preparar_datos()

    if df is not None and not df.empty:

        
        print("\nRESUMEN GENERAL")

        resultado = resumen(df)

        print("Cantidad de registros:", resultado["registros"])
        print("Cantidad de planteles:", resultado["planteles"])
        print(
            "Total de impuestos recaudados:",
            f'{resultado["impuesto_recaudado"]:,.2f}'
        )

        
        print("\nRECAUDACIÓN POR PLANTEL")

        resultado_plantel = recaudacion_planteles(df)

        print("\nPLANTEL CON MAYOR RECAUDACIÓN")
        print("Plantel:", resultado_plantel[0])
        print("Total recaudado:", f"{resultado_plantel[1]:,.2f}")

        # RECAUDACIÓN POR PRODUCTO
        print("\nRECAUDACIÓN POR PRODUCTO")

        resultado_producto = recaudacion_productos(df)

        print("\nPRODUCTO CON MAYOR RECAUDACIÓN")
        print("Producto:", resultado_producto[0])
        print("Total recaudado:", f"{resultado_producto[1]:,.2f}")

    else:
        print("No se encontraron datos para analizar.")