from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_CuotaBonoCaptura():

    df = agrupar_CuotaBonoCaptura() 

    if df is not None:
        exportar_csv(df, "CuotaBonoCaptura")

        crear_control_seguimiento(df, "CuotaBonoCaptura")

def agrupar_CuotaBonoCaptura():

    CuotaBonoCaptura = formato.grupo_06.CuotaBonoCaptura

    if not validar_estructura_archivo(CuotaBonoCaptura):
        print("No se agrupo el archivo CuotaBonoCaptura")  
    else:
        df = consolidar_archivo(CuotaBonoCaptura)


        df = df.reindex(columns=CuotaBonoCaptura["order_import"]) 

        return df