from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoCoberturaPDV():

    df = agrupar_BonoGastoFijoCoberturaPDV() 

    if df is not None:
        exportar_csv(df, "BonoGastoFijoCoberturaPDV")

        crear_control_seguimiento(df, "BonoGastoFijoCoberturaPDV")

def agrupar_BonoGastoFijoCoberturaPDV():

    BonoGastoFijoCoberturaPDV = formato.grupo_05.BonoGastoFijoCoberturaPDV

    if not validar_estructura_archivo(BonoGastoFijoCoberturaPDV):
        print("No se agrupo el archivo BonoGastoFijoCoberturaPDV")  
    else:
        df = consolidar_archivo(BonoGastoFijoCoberturaPDV)

        df['dsCodPDV'] = df['dsCodPDV'].astype(str).apply(lambda x: x.zfill(3))

        return df