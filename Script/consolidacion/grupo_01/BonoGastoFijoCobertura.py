from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoCobertura():

    df = agrupar_BonoGastoFijoCobertura() 

    if df is not None:
        exportar_csv(df, "BonoGastoFijoCobertura")

        crear_control_seguimiento(df, "BonoGastoFijoCobertura")

def agrupar_BonoGastoFijoCobertura():

    BonoGastoFijoCobertura = formato.grupo_01.BonoGastoFijoCobertura

    if not validar_estructura_archivo(BonoGastoFijoCobertura):
        print("No se agrupo el archivo BonoGastoFijoCobertura")

    else:
        df = consolidar_archivo(BonoGastoFijoCobertura)

        df = generate_new_fields(df, BonoGastoFijoCobertura)

        return df
