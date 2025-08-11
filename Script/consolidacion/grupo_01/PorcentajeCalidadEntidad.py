from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_PorcentajeCalidadEntidad():

    df = agrupar_PorcentajeCalidadEntidad() 

    if df is not None:
        exportar_csv(df, "PorcentajeCalidadEntidad")

        crear_control_seguimiento(df, "PorcentajeCalidadEntidad")

def agrupar_PorcentajeCalidadEntidad():

    PorcentajeCalidadEntidad = formato.grupo_01.PorcentajeCalidadEntidad

    if not validar_estructura_archivo(PorcentajeCalidadEntidad):
        print("No se agrupo el archivo PorcentajeCalidadEntidad")

    else:
        df = consolidar_archivo(PorcentajeCalidadEntidad)

        df = generar_fields_na(df, PorcentajeCalidadEntidad)

        # Transformando los encabezados
        df.rename(columns=PorcentajeCalidadEntidad["structure_final"], inplace=True)

        # Ordenando las columnas de mi import
        df = df.reindex(columns=PorcentajeCalidadEntidad["order_import"]) 

        return df
    