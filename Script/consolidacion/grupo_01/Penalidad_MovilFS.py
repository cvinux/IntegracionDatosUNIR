
from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *



def consolidar_Penalidad_MovilFS():

    # Extrayendo el diccionario de Penalidad_MovilFS
    Penalidad_MovilFS = formato.grupo_01.Penalidad_MovilFS


    df_01 = agrupar_PenalventaterminalesFS() 
    df_02 = agrupar_penalPostsinExp_FS()
    df_03 = agrupar_penalcobrocuotainicialfinanciamiento()
    df_04 = agrupar_PenalcredibiometriaPrePost()
    df_05 = agrupar_PenalFraudFS()
    df_06 = agrupar_PenalComparticionUsu()
    df_07 = agrupar_PenalMalOfrecimiento()
    df_08 = agrupar_PenaBajaOportunaUsuarios()

    # Concatenando df
    df = pd.concat([df_01, df_02, df_03, df_04, df_05, df_06, df_07, df_08], axis=0)

    if df is not None:

        df = generar_fields_0(df, Penalidad_MovilFS)

        df = generar_fields_blank(df, Penalidad_MovilFS)

        df = generate_new_fields(df, Penalidad_MovilFS)

        # Convertir dsPeriodoCarga a datetime y ajustar al día 15
        df['feCarga'] = pd.to_datetime(df['dsPeriodoCarga'], format='%Y%m') + pd.offsets.MonthBegin(0) + pd.DateOffset(days=14)
        df['feCarga'] = df['feCarga'].dt.strftime('%d/%m/%Y')

        
        # Convertir 'feBajaTx' a datetime NUEVA MODIFICACION
        df['feBajaTx'] = pd.to_datetime(df['feBajaTx'], format='%d/%m/%Y', errors='coerce')
        df['feTx'] = pd.to_datetime(df['feTx'], errors='coerce')

        # Generando el campo nuDias
        df["nuDias"] = (pd.to_datetime(df['feBajaTx'], format='%d/%m/%Y')-df["feTx"]).dt.days

        df['feTx'] = df['feTx'].dt.strftime('%d/%m/%Y')

        df = generar_hash(df, Penalidad_MovilFS)

        df = df.reindex(columns=Penalidad_MovilFS["order_import"])

        exportar_csv(df, "tsdPenalidadMovil")

        crear_control_seguimiento(df, "tsdPenalidadMovil")

def agrupar_PenalventaterminalesFS():

    PenalventaterminalesFS = formato.grupo_01.PenalventaterminalesFS

    if not validar_estructura_archivo(PenalventaterminalesFS):
        print("No se agrupo el archivo PenalventaterminalesFS")

    else:
        df = consolidar_archivo(PenalventaterminalesFS)

        # Transformando los encabezados
        df.rename(columns=PenalventaterminalesFS["structure_final"], inplace=True)

        return df
    
def agrupar_penalPostsinExp_FS():

    penalPostsinExp_FS = formato.grupo_01.penalPostsinExp_FS

    if not validar_estructura_archivo(penalPostsinExp_FS):
        print("No se agrupo el archivo penalPostsinExp_FS")

    else:
        df = consolidar_archivo(penalPostsinExp_FS)

        # Transformando los encabezados
        df.rename(columns=penalPostsinExp_FS["structure_final"], inplace=True)

        return df
    
def agrupar_penalcobrocuotainicialfinanciamiento():

    penalcobrocuotainicialfinanciamiento = formato.grupo_01.penalcobrocuotainicialfinanciamiento

    if not validar_estructura_archivo(penalcobrocuotainicialfinanciamiento):
        print("No se agrupo el archivo penalcobrocuotainicialfinanciamiento")

    else:
        df = consolidar_archivo(penalcobrocuotainicialfinanciamiento)

        # Transformando los encabezados
        df.rename(columns=penalcobrocuotainicialfinanciamiento["structure_final"], inplace=True)

        return df
    
 
def agrupar_PenalcredibiometriaPrePost():

    PenalcredibiometriaPrePost = formato.grupo_01.PenalcredibiometriaPrePost

    if not validar_estructura_archivo(PenalcredibiometriaPrePost):
        print("No se agrupo el archivo PenalcredibiometriaPrePost")

    else:
        df = consolidar_archivo(PenalcredibiometriaPrePost)

        # Transformando los encabezados
        df.rename(columns=PenalcredibiometriaPrePost["structure_final"], inplace=True)

        return df
    
#********************* Nuevas fuentes *********************
    

def agrupar_PenalFraudFS():

    PenalFraudFS = formato.grupo_01.PenalFraudFS

    if not validar_estructura_archivo(PenalFraudFS):
        print("No se agrupo el archivo PenalFraudFS")

    else:
        df = consolidar_archivo(PenalFraudFS)

        # Transformando los encabezados
        df.rename(columns=PenalFraudFS["structure_final"], inplace=True)

        return df
    
def agrupar_PenalComparticionUsu():

    PenalComparticionUsu = formato.grupo_01.PenalComparticionUsu

    if not validar_estructura_archivo(PenalComparticionUsu):
        print("No se agrupo el archivo PenalComparticionUsu")

    else:
        df = consolidar_archivo(PenalComparticionUsu)

        # Transformando los encabezados
        df.rename(columns=PenalComparticionUsu["structure_final"], inplace=True)

        return df
    
def agrupar_PenalMalOfrecimiento():

    PenalMalOfrecimiento = formato.grupo_01.PenalMalOfrecimiento

    if not validar_estructura_archivo(PenalMalOfrecimiento):
        print("No se agrupo el archivo PenalMalOfrecimiento")

    else:
        df = consolidar_archivo(PenalMalOfrecimiento)

        # Transformando los encabezados
        df.rename(columns=PenalMalOfrecimiento["structure_final"], inplace=True)

        return df
    
def agrupar_PenaBajaOportunaUsuarios():

    PenaBajaOportunaUsuarios = formato.grupo_01.PenaBajaOportunaUsuarios

    if not validar_estructura_archivo(PenaBajaOportunaUsuarios):
        print("No se agrupo el archivo PenaBajaOportunaUsuarios")

    else:
        df = consolidar_archivo(PenaBajaOportunaUsuarios)

        # Transformando los encabezados
        df.rename(columns=PenaBajaOportunaUsuarios["structure_final"], inplace=True)

        return df
    

