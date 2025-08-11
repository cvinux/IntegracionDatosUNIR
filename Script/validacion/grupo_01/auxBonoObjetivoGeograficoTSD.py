from modules.librerias import *
from modules.alertas import *
from modules.agrupacion import *


def consolidar_auxBonoObjetivoGeograficoTSD():

    df = agrupar_auxBonoObjetivoGeograficoTSD() 

    exportar_csv(df, "auxBonoObjetivoGeograficoTSD")

    crear_control_seguimiento(df, "auxBonoObjetivoGeograficoTSD")

def agrupar_auxBonoObjetivoGeograficoTSD():

    auxBonoObjetivoGeograficoTSD = formato.grupo_01.auxBonoObjetivoGeograficoTSD

    if not validar_archivo(auxBonoObjetivoGeograficoTSD):
        print("No se agrupo el archivo auxBonoObjetivoGeograficoTSD")

    else:
        df = consolidar_archivo(auxBonoObjetivoGeograficoTSD)
        
        # Ordenando las columnas de mi import
        df = df.reindex(columns=auxBonoObjetivoGeograficoTSD["order_import"]) 

        return df
    