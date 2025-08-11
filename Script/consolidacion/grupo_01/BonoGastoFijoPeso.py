from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoPeso():

    df = agrupar_BonoGastoFijoPeso() 
    if df is not None:
        exportar_csv(df, "BonoGastoFijoPeso")

        crear_control_seguimiento(df, "BonoGastoFijoPeso")

def agrupar_BonoGastoFijoPeso():

    BonoGastoFijoPesoB2C = formato.grupo_01.BonoGastoFijoPesoB2C
    BonoGastoFijoPesoB2B = formato.grupo_01.BonoGastoFijoPesoB2B

    if not validar_estructura_archivo(BonoGastoFijoPesoB2C) or not validar_estructura_archivo(BonoGastoFijoPesoB2B):
        if not validar_estructura_archivo(BonoGastoFijoPesoB2C):
            print("No se agrupo el archivo BonoGastoFijoPeso B2C")       
        else:
            print("No se agrupo el archivo BonoGastoFijoPeso B2B")  
    else:
        df_01 = consolidar_archivo(BonoGastoFijoPesoB2C)
        df_02 = consolidar_archivo(BonoGastoFijoPesoB2B)

        # Concatenando df
        df = pd.concat([df_01, df_02], axis=0)

        return df