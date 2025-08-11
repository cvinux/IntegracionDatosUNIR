from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_ObjetivosRetenciones():

    df = agrupar_ObjetivosRetenciones_Movil() 

    if df is not None:
        exportar_csv(df, "ObjetivosRetenciones")

        crear_control_seguimiento(df, "ObjetivosRetenciones")

def agrupar_ObjetivosRetenciones_Movil():

    ObjetivosRetenciones_Movil = formato.grupo_01.ObjetivosRetenciones_Movil

    if not validar_estructura_archivo(ObjetivosRetenciones_Movil):
        print("No se agrupo el archivo ObjetivosRetenciones_Movil")

    else:
        df = consolidar_archivo(ObjetivosRetenciones_Movil)

        # Generando el campo nuIndCumpServicio
        df["nuIndCumpServicio"] = "0"

        # Transformando los encabezados
        df.rename(columns=ObjetivosRetenciones_Movil["structure_final"], inplace=True)
   
        # Generando el campo feCarga
        df["feCarga"] = pd.to_datetime(df['fePeriodo']) + pd.offsets.MonthBegin(0) + pd.DateOffset(days=14)
        df['feCarga'] = df['feCarga'].dt.strftime('%d/%m/%Y')
        df['dsPeriodoCarga'] = pd.to_datetime(df['fePeriodo']).dt.strftime('%Y%m')
        df['fePeriodo'] = pd.to_datetime(df['fePeriodo'])
        
        # Ordenando las columnas de mi import
        df = df.reindex(columns=ObjetivosRetenciones_Movil["order_import"]) 

        df = generar_fields_0(df, ObjetivosRetenciones_Movil)

        # Generando el hash 
        df = generar_hash(df, ObjetivosRetenciones_Movil)

        return df
    