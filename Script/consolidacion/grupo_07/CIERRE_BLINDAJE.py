from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_CIERRE_BLINDAJE():

    df = agrupar_CIERRE_BLINDAJE() 

    if df is not None:
        df = df.drop_duplicates(subset=['ID_CLIENTE','RUC','TELEFONO'])
        exportar_csv(df, "CIERRE_BLINDAJE")
        crear_control_seguimiento(df, "CIERRE_BLINDAJE")

def agrupar_CIERRE_BLINDAJE():

    CIERRE_BLINDAJE = formato.grupo_07.CIERRE_BLINDAJE

    if not validar_estructura_archivo(CIERRE_BLINDAJE):
        print("No se agrupo el archivo CIERRE_BLINDAJE")  
    else:
        df = consolidar_archivo(CIERRE_BLINDAJE)

        df = df.reindex(columns=CIERRE_BLINDAJE["order_import"]) 

        return df