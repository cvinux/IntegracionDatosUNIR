from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoCoberturaACE():

    df = agrupar_BonoGastoFijoCoberturaACE() 

    if df is not None:
        exportar_csv(df, "BonoGastoFijoCoberturaACE")

        crear_control_seguimiento(df, "BonoGastoFijoCoberturaACE")

def agrupar_BonoGastoFijoCoberturaACE():

    BonoGastoFijoCoberturaACE = formato.grupo_06.BonoGastoFijoCoberturaACE

    if not validar_estructura_archivo(BonoGastoFijoCoberturaACE):
        print("No se agrupo el archivo BonoGastoFijoCoberturaACE")  
    else:
        df = consolidar_archivo(BonoGastoFijoCoberturaACE)


        df = df.reindex(columns=BonoGastoFijoCoberturaACE["order_import"]) 

        return df