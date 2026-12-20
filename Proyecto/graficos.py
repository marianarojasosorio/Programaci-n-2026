'Graficar el comportamiento del impuesto recadudado de hidrocarburos de enero a octubre 2024'

import matplotlib.pyplot as plt
import pandas as pd

from datos import preparar_datos

def graficar_tendencias(df):

    serie_x = "Mes"
    filtro = ["Impuesto recaudado"]
   

    datos = df.groupby(serie_x)[filtro].sum().reset_index()
    orden_meses=[
      'Enero','Febrero', 'Marzo', 'Abril','Mayo','Junio', 'Julio', 'Agosto', 'Septiembre','Octubre'
    ]
  
    
    datos[serie_x] = datos[serie_x].astype(str).str.strip().str.capitalize()
    datos[serie_x] = pd.Categorical(
        datos[serie_x],
        categories=orden_meses,
        ordered=True
    )
    
    datos = datos.sort_values(serie_x)
    
    grafico = datos.plot(
        x=serie_x,
        y=filtro,
        kind="line",
        marker="o",
        title="Impuestos recaudados por medio de los hidrocarburos de enero a octubre 2024",
        xlabel="Mes",
        ylabel="Impuesto recaudado",
        figsize=(10, 6)
    )

    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    return grafico

    
if __name__ == "__main__":
    from datos import cargar_datos
    import pandas as pd

    df = preparar_datos()

    if df is not None and not df.empty:
        graficar_tendencias(df)
        plt.show()
    else:
        print("No se encontraron datos para graficar.")