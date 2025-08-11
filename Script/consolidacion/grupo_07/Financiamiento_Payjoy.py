from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_Financiamiento_Payjoy():

    df = agrupar_Financiamiento_Payjoy() 
    if df is not None:
        df = df.drop_duplicates(subset=['ORDER_KEY','ORDER_ACTION_START_DATE','CUSTOMER_KEY','SUBSCRIBER_KEY','TELEFONO'])
        exportar_csv(df, "Financiamiento_Payjoy")
        crear_control_seguimiento(df, "Financiamiento_Payjoy")

def agrupar_Financiamiento_Payjoy():

    Financiamiento_Payjoy = formato.grupo_07.Financiamiento_Payjoy

    if not validar_estructura_archivo(Financiamiento_Payjoy):
        print("No se agrupo el archivo Financiamiento_Payjoy")  
    else:
        df = consolidar_archivo(Financiamiento_Payjoy)

        df.rename(columns=Financiamiento_Payjoy["structure_final"], inplace=True)

        df = df.reindex(columns=Financiamiento_Payjoy["order_import"]) 

        return df