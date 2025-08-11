from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoPDV():

    df = agrupar_BonoGastoFijoPDV() 

    if df is not None:
        exportar_csv(df, "BonoGastoFijoPDV")

        crear_control_seguimiento(df, "BonoGastoFijoPDV")

def agrupar_BonoGastoFijoPDV():

    BonoGastoFijoPDV = formato.grupo_05.BonoGastoFijoPDV

    if not validar_estructura_archivo(BonoGastoFijoPDV):
        print("No se agrupo el archivo BonoGastoFijoPDV")  
    else:
        df = consolidar_archivo(BonoGastoFijoPDV)

        SIAM = formato.grupo_05.SIAM

        if not validar_estructura_archivo(SIAM):
            print("No se agrupo el archivo SIAM")  
        else:
            df_aux = consolidar_archivo(SIAM)

            # Validando llave SIAM
            df_aux['JVVEC_VNRO_DOCUMENTO'] = df_aux['JVVEC_VNRO_DOCUMENTO'].fillna('0').replace('', '0').astype(str).apply(lambda x: '0' if x == '0' else x.zfill(8))
           

            # Cruzando llaves
            df['DNI_Vendedor'] = df['DNI_Vendedor'].fillna('0').replace('', '0').astype(str).apply(lambda x: '0' if x == '0' else x.zfill(8))
            df_filtered = df[df['dsCombo'].isin(["Bono_Horizontal", "Bono_Migra_FTTH", "Bono_Vertical","BONO_INCREMENTAL"])]

            # Lista de columnas a excluir
            columnas_a_excluir = ["dsCodPDV", "dsDescPDV", "Nombre_Vendedor", "Fecha_Alta"]

            merged_df = pd.merge(df_filtered, df_aux, how='left', left_on='DNI_Vendedor', right_on='JVVEC_VNRO_DOCUMENTO')

            # Eliminar las columnas no deseadas
            merged_df = merged_df.drop(columns=columnas_a_excluir)

            merged_df["Nombre_Vendedor"] = (merged_df["JVVEC_VPRI_NOMBRE"].fillna("")  + " "  +  merged_df["JVVEC_VAPELLIDO_PATERNO"].fillna("")  + " "  +  merged_df["JVVEC_VAPELLIDO_MATERNO"].fillna("")).str.strip()  

            # Crear un diccionario de mapeo
           
            merged_df.loc[merged_df['idCanal'] == "47", 'Fecha_Alta'] = merged_df['FECHA_MODIFICACION_STD']
            merged_df.loc[merged_df['idCanal'].isin(["64", "65"]), 'Fecha_Alta'] = merged_df['FECHA_ALTA_STD']        
            
            merged_df.rename(columns=BonoGastoFijoPDV["structure_final"], inplace=True)     
            
            merged_df.drop(['JVVEC_VNRO_DOCUMENTO','JVVEC_VPRI_NOMBRE', 'JVVEC_VAPELLIDO_PATERNO', 'JVVEC_VAPELLIDO_MATERNO','FECHA_MODIFICACION_STD','FECHA_ALTA_STD'], axis=1, inplace=True)


            df_not_merged = df[~ df['dsCombo'].isin(["Bono_Horizontal", "Bono_Migra_FTTH", "Bono_Vertical","BONO_INCREMENTAL"])]


            # Concatenar los resultados
            df = pd.concat([merged_df, df_not_merged], ignore_index=True)
            df['dsCodPDV'] = df['dsCodPDV'].fillna('000').astype(str).apply(lambda x: '' if x == '' else x.zfill(3))


            df['Nombre_Vendedor'] = df['Nombre_Vendedor'].fillna('0').astype(str)
            
            default_date = pd.to_datetime('01/01/1990', format='%d/%m/%Y')
            df['Fecha_Alta']=df['Fecha_Alta'].fillna(default_date)  
            
            
            df = df.reindex(columns=BonoGastoFijoPDV["order_import"])  
            
            
        return df