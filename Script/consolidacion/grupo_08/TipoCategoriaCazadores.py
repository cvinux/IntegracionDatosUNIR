from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_TipoCategoriaCazadores():

    df = agrupar_TipoCategoriaCazadores() 

    if df is not None:
        #df = df.drop_duplicates(subset=['dsRucCliente'])
        exportar_csv(df, "TipoCategoriaCazadores")
        crear_control_seguimiento(df, "TipoCategoriaCazadores")

def agrupar_TipoCategoriaCazadores():

     TipoCategoriaCazadores = formato.grupo_08.TipoCategoriaCazadores

     if not validar_estructura_archivo(TipoCategoriaCazadores,extension="csv",delimiter="|"):
        print("No se agrupo el archivo TipoCategoriaCazadores")  
     else:
        df = consolidar_archivo(TipoCategoriaCazadores,extension="csv", delimiter="|")

        df.rename(columns=TipoCategoriaCazadores["structure_final"], inplace=True)
        df = generate_new_fields(df, TipoCategoriaCazadores)

        df = df.reindex(columns=TipoCategoriaCazadores["order_import"]) 

     return df
