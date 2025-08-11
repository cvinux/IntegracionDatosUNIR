from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_tsdPagoDiferido():

    df_01 = agrupar_PagoDiferidoFija() 
    df_02 = agrupar_PagoDiferidoMovil() 

    # Concatenando df
    df = pd.concat([df_01, df_02], axis=0)

    if df is not None:
        exportar_csv(df, "tsdPagoDiferido")

        crear_control_seguimiento(df, "tsdPagoDiferido")

def agrupar_PagoDiferidoFija():

    PagoDiferidoFija = formato.grupo_02.PagoDiferidoFija

    if not validar_estructura_archivo(PagoDiferidoFija, extension="csv"):
        print("No se agrupo el archivo PagoDiferidoFija")

    else:
        df = consolidar_archivo(PagoDiferidoFija, extension="csv")
        
        # Ordenando las columnas de mi import
        df["idOrden"] = df["dsPeticion"]
        df = generar_fields_na(df, PagoDiferidoFija)
        df = generar_fields_0(df, PagoDiferidoFija)
        df = generate_new_fields(df, PagoDiferidoFija)
        df = df.reindex(columns=PagoDiferidoFija["order_import"]) 

        return df
    
def agrupar_PagoDiferidoMovil():

    PagoDiferidoMovil = formato.grupo_02.PagoDiferidoMovil

    if not validar_estructura_archivo(PagoDiferidoMovil, extension="csv"):
        print("No se agrupo el archivo PagoDiferidoMovil")

    else:
        df = consolidar_archivo(PagoDiferidoMovil, extension="csv")
        
        # Ordenando las columnas de mi import
        
        df = generar_fields_na(df, PagoDiferidoMovil)
        df = generar_fields_0(df, PagoDiferidoMovil)
        df = generate_new_fields(df, PagoDiferidoMovil)
        df = df.reindex(columns=PagoDiferidoMovil["order_import"]) 

        return df