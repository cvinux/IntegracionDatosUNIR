from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_AuxBlindaje():

    df = agrupar_AuxBlindaje() 

    if df is not None:
        df = df.drop_duplicates(subset=['dsRucCliente'])
        exportar_csv(df, "AuxBlindaje")
        crear_control_seguimiento(df, "AuxBlindaje")

def agrupar_AuxBlindaje():

    AuxBlindaje = formato.grupo_07.AuxBlindaje

    if not validar_estructura_archivo(AuxBlindaje):
        print("No se agrupo el archivo AuxBlindaje")  
    else:
        df = consolidar_archivo(AuxBlindaje)

        df.rename(columns=AuxBlindaje["structure_final"], inplace=True)
        df = generate_new_fields(df, AuxBlindaje)

        df = df.reindex(columns=AuxBlindaje["order_import"]) 

        return df