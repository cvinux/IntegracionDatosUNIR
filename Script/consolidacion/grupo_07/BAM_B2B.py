from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BAM_B2B():

    df = agrupar_BAM_B2B() 

    if df is not None:
        df = df.drop_duplicates(subset=['order_key','suscriber','telefono'])
        exportar_csv(df, "BAM_B2B")
        crear_control_seguimiento(df, "BAM_B2B")

def agrupar_BAM_B2B():

    BAM_B2B = formato.grupo_07.BAM_B2B

    if not validar_estructura_archivo(BAM_B2B):
        print("No se agrupo el archivo BAM_B2B")  
    else:
        df = consolidar_archivo(BAM_B2B)


        df = df.reindex(columns=BAM_B2B["order_import"]) 

        return df