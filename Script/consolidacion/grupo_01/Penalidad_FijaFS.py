
from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_Penalidad_FijaFS():

    # Extrayendo el diccionario de Penalidad_FijaFS
    Penalidad_FijaFS = formato.grupo_01.Penalidad_FijaFS


    df_01 = agrupar_PenalMigraDown_FSFija() 
    df_02 = agrupar_PenalFraud_FSFija()
    df_03 = agrupar_PenalPreventiva_FSFija()
    df_04 = agrupar_PenalBaja_x_Alta_B2B_FSFija()
    df_05 = agrupar_PenalIncumplimiento_FSFija()


    # Concatenando df
    df = pd.concat([df_01, df_02, df_03, df_04, df_05], axis=0)

    if df is not None:

        # Generando campo nuDiasFeAltaFeBaja
        df["nuDiasFeAltaFeBaja"] = (df['feBajaTx'] - df['feTX']).dt.days
        df['nuDiasFeAltaFeBaja'] = df['nuDiasFeAltaFeBaja'].astype(str)

        # Generando el campo
        df["idCanalComisionUsuAmd"] = df["idCanalComisionUsu"]

        # Formateo campo feAlta
        df['feAlta'] = pd.to_datetime(df['feAlta'])

        df = generar_hash(df, Penalidad_FijaFS)

        df = df.reindex(columns=Penalidad_FijaFS["order_import"])
    
        exportar_csv(df, "tsdPenalidadFijaFS")

        crear_control_seguimiento(df, "tsdPenalidadFijaFS")

def agrupar_PenalMigraDown_FSFija():

    PenalMigraDown_FSFija = formato.grupo_01.PenalMigraDown_FSFija

    if not validar_estructura_archivo(PenalMigraDown_FSFija):
        print("No se agrupo el archivo PenalMigraDown_FSFija")

    else:
        df = consolidar_archivo(PenalMigraDown_FSFija)

        df = generar_fields_0(df, PenalMigraDown_FSFija)

        df = generate_new_fields(df, PenalMigraDown_FSFija)

        # Transformando los encabezados
        df.rename(columns=PenalMigraDown_FSFija["structure_final"], inplace=True)

        return df

def agrupar_PenalFraud_FSFija():

    PenalFraud_FSFija = formato.grupo_01.PenalFraud_FSFija

    if not validar_estructura_archivo(PenalFraud_FSFija):
        print("No se agrupo el archivo PenalFraud_FSFija")

    else:
        df = consolidar_archivo(PenalFraud_FSFija)

        df = generar_fields_0(df, PenalFraud_FSFija)

        df = generate_new_fields(df, PenalFraud_FSFija)


        
        return df
    
def agrupar_PenalPreventiva_FSFija():

    PenalPreventiva_FSFija = formato.grupo_01.PenalPreventiva_FSFija

    if not validar_estructura_archivo(PenalPreventiva_FSFija):
        print("No se agrupo el archivo PenalPreventiva_FSFija")

    else:
        df = consolidar_archivo(PenalPreventiva_FSFija)

        df = generar_fields_0(df, PenalPreventiva_FSFija)

        df = generate_new_fields(df, PenalPreventiva_FSFija)
     

        return df
    

def agrupar_PenalBaja_x_Alta_B2B_FSFija():

    PenalBaja_x_Alta_B2B_FSFija = formato.grupo_06.PenalBaja_x_Alta_B2B_FSFija

    if not validar_estructura_archivo(PenalBaja_x_Alta_B2B_FSFija):
        print("No se agrupo el archivo PenalBaja_x_Alta_B2B_FSFija")  
    else:
        df = consolidar_archivo(PenalBaja_x_Alta_B2B_FSFija)

        df = generate_new_fields(df, PenalBaja_x_Alta_B2B_FSFija)

        df = generar_fields_0(df, PenalBaja_x_Alta_B2B_FSFija)

        df = generar_fields_blank(df, PenalBaja_x_Alta_B2B_FSFija)

        # Generando campos fechas
        default_date = pd.to_datetime('01/01/1990', format='%d/%m/%Y')
        df['fec_alta']=df['fec_alta'].fillna(default_date)  

        default_date = pd.to_datetime('01/01/1970', format='%d/%m/%Y')
        df['feBajaTx']=df['feBajaTx'].fillna(default_date)  

        # Generando el campo feTX
        df["feTX"] = df['fec_alta']


        df.rename(columns=PenalBaja_x_Alta_B2B_FSFija["structure_final"], inplace=True)  

        return df
    

def agrupar_PenalIncumplimiento_FSFija():

    PenalIncumplimiento_FSFija = formato.grupo_01.PenalIncumplimiento_FSFija

    if not validar_estructura_archivo(PenalIncumplimiento_FSFija):
        print("No se agrupo el archivo PenalIncumplimiento_FSFija")

    else:
        df = consolidar_archivo(PenalIncumplimiento_FSFija)

        df = generar_fields_0(df, PenalIncumplimiento_FSFija)

        df = generate_new_fields(df, PenalIncumplimiento_FSFija)
     

        return df