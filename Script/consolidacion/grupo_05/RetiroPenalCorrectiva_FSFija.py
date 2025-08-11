from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_RetiroPenalCorrectiva_FSFija():

    df = agrupar_RetiroPenalCorrectiva_FSFija() 

    if df is not None:
        exportar_csv(df, "RetiroPenalCorrectiva_FSFija")

        crear_control_seguimiento(df, "RetiroPenalCorrectiva_FSFija")

def agrupar_RetiroPenalCorrectiva_FSFija():

    RetiroPenalCorrectiva_FSFija = formato.grupo_05.RetiroPenalCorrectiva_FSFija

    if not validar_estructura_archivo(RetiroPenalCorrectiva_FSFija):
        print("No se agrupo el archivo RetiroPenalCorrectiva_FSFija")  
    else:
        df = consolidar_archivo(RetiroPenalCorrectiva_FSFija)

        df.rename(columns=RetiroPenalCorrectiva_FSFija["structure_final"], inplace=True)

        df = generar_fields_0(df, RetiroPenalCorrectiva_FSFija)
        df = generate_new_fields(df, RetiroPenalCorrectiva_FSFija)
        df = generar_fields_blank(df, RetiroPenalCorrectiva_FSFija)

        # df['feAlta'] = df['feAlta'].fillna('01/01/1990', inplace=True) 
        df.fillna({'feAlta':'01/01/1990'}, inplace=True) 
        df['feAlta'] = pd.to_datetime(df['feAlta'])

        df.fillna({'feBajaTx':'01/01/1970'}, inplace=True) 
        # df['feBajaTx'] = df['feBajaTx'].fillna('01/01/1970', inplace=True) 
        df['feBajaTx'] = pd.to_datetime(df['feBajaTx'])

        df["nuDiasFeAltaFeBaja"] = (df['feBajaTx'] - df['feTX']).dt.days

        df["idCanalComisionUsuAmd"] = df["idCanalComisionUsu"]

        df = generar_hash(df, RetiroPenalCorrectiva_FSFija) 

        df = df.reindex(columns=RetiroPenalCorrectiva_FSFija["order_import"])     
        return df