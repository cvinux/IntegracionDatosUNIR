from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_MaestraCuotaNegociosTSD():

    # Extrayendo el diccionario de Penalidad_FijaFS
    MaestraCuotaNegociosTSD = formato.grupo_01.MaestraCuotaNegociosTSD

    df_01 = agrupar_BonoGestionneg() 
    df_02 = agrupar_fijaingre() 

    # Concatenando df
    df = pd.concat([df_01, df_02], axis=0)

    if df is not None:

        # Completando campos con valor 0
        df = generar_fields_0(df, MaestraCuotaNegociosTSD)

        # Generando el hash 
        df = generar_hash(df, MaestraCuotaNegociosTSD)

        # Transformando el nombre del hash a id
        df.rename(columns={"idHash":"id"}, inplace=True)

        # Generando el campo periodocarga
        df["periodocarga"] = df["periodo"]

        # Generando el campo negocio
        df["negocio"] = ""

        # Generando el campo fechacarga, feInicio, feFin
        df["fechacarga"] = pd.to_datetime(df['periodo'], format='%Y%m') + pd.offsets.MonthBegin(0) + pd.DateOffset(days=14)
        df["feInicio"] = df["fechacarga"]
        df["feFin"] = df["fechacarga"]

        # Ordenando las columnas de mi import
        df = df.reindex(columns=MaestraCuotaNegociosTSD["order_import"]) 
    
        exportar_csv(df, "MaestraCuotaNegociosTSD")

        crear_control_seguimiento(df, "MaestraCuotaNegociosTSD")
        

def agrupar_BonoGestionneg():

    BonoGestionneg = formato.grupo_01.BonoGestionneg

    if not validar_estructura_archivo(BonoGestionneg):
        print("No se agrupo el archivo BonoGastoFijoCobertura")

    else:
        df = consolidar_archivo(BonoGestionneg)

        # Transformando los encabezados
        df.rename(columns=BonoGestionneg["structure_final"], inplace=True)
        return df
    
def agrupar_fijaingre():

    fijaingre = formato.grupo_01.fijaingre

    if not validar_estructura_archivo(fijaingre):
        print("No se agrupo el archivo fijaingre")

    else:
        df = consolidar_archivo(fijaingre)
        
        # Transformando los encabezados
        df.rename(columns=fijaingre["structure_final"], inplace=True)

        return df