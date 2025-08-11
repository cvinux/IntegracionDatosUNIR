from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_auxCoberturaNodosCobranzas():

    df = agrupar_auxCoberturaNodosCobranzas() 

    if df is not None:
        exportar_csv(df, "auxCoberturaNodosCobranzas")

        crear_control_seguimiento(df, "auxCoberturaNodosCobranzas")

def agrupar_auxCoberturaNodosCobranzas():

    auxCoberturaNodosCobranzas = formato.grupo_06.CoberturaNodosCobranza

    if not validar_estructura_archivo(auxCoberturaNodosCobranzas):
        print("No se agrupo el archivo auxCoberturaNodosCobranzas")  
    else:
        df = consolidar_archivo(auxCoberturaNodosCobranzas)

        df['Periodo'] = df['Hoy'].apply(lambda x: x.replace(day=1))

        df = df.reindex(columns=auxCoberturaNodosCobranzas["order_import"]) 

        return df



    