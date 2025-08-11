from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_FuenteTopeBonoBlindaje():

    df = agrupar_FuenteTopeBonoBlindaje() 
    if df is not None:
        df = df.drop_duplicates(subset=['codcanal','ruc'])
        exportar_csv(df, "FuenteTopeBonoBlindaje")
        crear_control_seguimiento(df, "FuenteTopeBonoBlindaje")

def agrupar_FuenteTopeBonoBlindaje():

    FuenteTopeBonoBlindaje = formato.grupo_07.FuenteTopeBonoBlindaje

    if not validar_estructura_archivo(FuenteTopeBonoBlindaje):
        print("No se agrupo el archivo FuenteTopeBonoBlindaje")  
    else:
        df = consolidar_archivo(FuenteTopeBonoBlindaje)

        

        df = df.reindex(columns=FuenteTopeBonoBlindaje["order_import"]) 

        return df