from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_Ventas_iphone15():

    df = agrupar_Ventas_iphone15() 

    if df is not None:
        df = df.drop_duplicates(subset=['ORDER_KEY','TELEFONO'])
        exportar_csv(df, "Ventas_iphone15")
        crear_control_seguimiento(df, "Ventas_iphone15")

def agrupar_Ventas_iphone15():

    Ventas_iphone15 = formato.grupo_07.Ventas_iphone15

    if not validar_estructura_archivo(Ventas_iphone15):
        print("No se agrupo el archivo Ventas_iphone15")  
    else:
        df = consolidar_archivo(Ventas_iphone15)

        df.rename(columns=Ventas_iphone15["structure_final"], inplace=True)
        df = generate_new_fields(df, Ventas_iphone15)

        df = df.reindex(columns=Ventas_iphone15["order_import"]) 

        return df