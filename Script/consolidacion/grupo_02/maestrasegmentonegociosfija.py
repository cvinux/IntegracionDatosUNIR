from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_maestrasegmentonegociosfija():

    df = agrupar_maestrasegmentonegociosfija() 

    if df is not None:
        exportar_csv(df, "maestrasegmentonegociosfija")

        crear_control_seguimiento(df, "maestrasegmentonegociosfija")

def agrupar_maestrasegmentonegociosfija():

    maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

    if not validar_estructura_archivo(maestrasegmentonegociosfija, extension="txt"):
        print("No se agrupo el archivo maestrasegmentonegociosfija")

    else:
        df = consolidar_archivo(maestrasegmentonegociosfija, extension="txt")

        # Transformando los encabezados
        df.rename(columns=maestrasegmentonegociosfija["structure_final"], inplace=True)
        
        # Ordenando las columnas de mi import
        df = df.reindex(columns=maestrasegmentonegociosfija["order_import"]) 
        df = generar_fields_na(df, maestrasegmentonegociosfija)
        df = generate_new_fields(df, maestrasegmentonegociosfija)

        df["dsRazonSocial"] = df["dsRazonSocial"].str.slice(0, 99)
        
        # Generando el hash 
        df = generar_hash(df, maestrasegmentonegociosfija)

        return df