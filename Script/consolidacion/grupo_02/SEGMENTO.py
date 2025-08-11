from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_SEGMENTO():

    df = agrupar_SEGMENTO() 

    if df is not None:
        exportar_csv(df, "SEGMENTO")

        crear_control_seguimiento(df, "SEGMENTO")

def agrupar_SEGMENTO():

    SEGMENTO = formato.grupo_02.SEGMENTO

    if not validar_estructura_archivo(SEGMENTO, extension="txt"):
        print("No se agrupo el archivo SEGMENTO")

    else:
        df = consolidar_archivo(SEGMENTO, extension="txt")

        # Transformando los encabezados
        df.rename(columns=SEGMENTO["structure_final"], inplace=True)
        
        # Ordenando las columnas de mi import
        df = df.reindex(columns=SEGMENTO["order_import"]) 
        df = generar_fields_na(df, SEGMENTO)

        df["dsRazonSocial"] = df["dsRazonSocial"].str.slice(0, 99)
        
        # Generando el hash 
        df = generar_hash(df, SEGMENTO)

        return df