from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_MaestraCarteraNegociosMovilCAEQ():

    df = agrupar_Cartera_Caeq() 

    if df is not None:
        exportar_csv(df, "MaestraCarteraNegociosMovilCAEQ")

        crear_control_seguimiento(df, "MaestraCarteraNegociosMovilCAEQ")

def agrupar_Cartera_Caeq():

    Cartera_Caeq = formato.grupo_02.Cartera_Caeq

    if not validar_estructura_archivo(Cartera_Caeq, extension="txt"):
        print("No se agrupo el archivo Cartera_Caeq")

    else:
        df = consolidar_archivo(Cartera_Caeq, extension="txt")

        # Transformando los encabezados
        df.rename(columns=Cartera_Caeq["structure_final"], inplace=True)
        
        # Ordenando las columnas de mi import
        df = df.reindex(columns=Cartera_Caeq["order_import"]) 

        df = generar_fields_0(df, Cartera_Caeq)
        df = generar_fields_na(df, Cartera_Caeq)
        df = generate_new_fields(df, Cartera_Caeq)

        # Generando el hash 
        df = generar_hash(df, Cartera_Caeq)

        return df