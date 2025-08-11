from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BajasModuladorCazador_Movil():

    df = agrupar_BajasModuladorCazador_Movil() 

    if df is not None:
        #df = df.drop_duplicates(subset=['dsRucCliente'])
        exportar_csv(df, "BajasModuladorCazador_Movil")
        crear_control_seguimiento(df, "BajasModuladorCazador_Movil")

def agrupar_BajasModuladorCazador_Movil():

     BajasModuladorCazador = formato.grupo_08.BajasModuladorCazador_Movil

     if not validar_estructura_archivo(BajasModuladorCazador,extension="csv",delimiter="|"):
        print("No se agrupo el archivo BajasModuladorCazador_Movil")  
     else:
        df = consolidar_archivo(BajasModuladorCazador,extension="csv", delimiter="|")

        df.rename(columns=BajasModuladorCazador["structure_final"], inplace=True)
        df = generate_new_fields(df, BajasModuladorCazador)

        df = df.reindex(columns=BajasModuladorCazador["order_import"]) 

     return df
