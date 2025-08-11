from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *

def consolidar_tsdPenalidadFija():

    tsdPenalidadFija = formato.grupo_04.tsdPenalidadFija

    df = agrupar_tsdPenalidadFija() 
    
    if df is not None:
        # Generando el IdHash
        df['FechaBajatx'] = df['FechaBajatx'].dt.strftime('%d/%m/%Y')
        df = generar_hash(df, tsdPenalidadFija)
        df.rename(columns={"idHash":"IdHash"}, inplace = True)
        
        df = df.drop_duplicates(subset=['IdHash'])

        # Ordenando el dataframe
        df = df.reindex(columns=tsdPenalidadFija["order_import"]) 

        exportar_csv(df, "tsdPenalidadFija")

        crear_control_seguimiento(df, "tsdPenalidadFija")

def agrupar_tsdPenalidadFija():

    tsdPenalidadFija = formato.grupo_04.tsdPenalidadFija

    if not validar_estructura_archivo(tsdPenalidadFija, extension="txt",delimiter='\t'):
        print("No se agrupo el archivo Retencionesfijapenalidadbajas.txt")

    else:
        df = consolidar_archivo(tsdPenalidadFija, extension="txt",delimiter='\t')

        # Generando nuevas columnas
        df = generate_new_fields(df, tsdPenalidadFija)

        # Transformando los encabezados
        df.rename(columns=tsdPenalidadFija["structure_final"], inplace=True)

        df = generar_fields_na(df, tsdPenalidadFija)

        df = generar_fields_blank(df, tsdPenalidadFija)

        ConsolidadoFija = formato.grupo_04.ConsolidadoFija
        ConsolidadoFija_N1 = formato.grupo_04.ConsolidadoFija_N1
        ConsolidadoFija_N2 = formato.grupo_04.ConsolidadoFija_N2
        ConsolidadoFija_N3 = formato.grupo_04.ConsolidadoFija_N3

        if not validar_estructura_archivo(ConsolidadoFija, extension="csv"):
            print("No se agrupo el archivo ConsolidadoFija.csv")
        else:
            aux_df = consolidar_archivo(ConsolidadoFija, extension="csv")

            # Generando campo FechaTx
            df["tmp_fk"] = df["Telefono"]+df["CanalIdNuevo"]+df["Ruc"]

            aux_df = generar_fields_blank(aux_df, ConsolidadoFija)
            aux_df["tmp_aux_fk"] = aux_df["telefono"]+aux_df["CanalId"]+aux_df["Ruc"]
            aux_df = aux_df.drop_duplicates(subset=['tmp_aux_fk'])

            df = pd.merge(df, aux_df[['tmp_aux_fk', 'FechaAlta']], left_on='tmp_fk', right_on='tmp_aux_fk', how='left')

            df.rename(columns={"FechaAlta":"FechaTx"}, inplace=True)

            df.drop(['tmp_aux_fk'], axis=1, inplace=True)

        if not validar_estructura_archivo(ConsolidadoFija_N1, extension="csv"):
            print("No se agrupo el archivo ConsolidadoFija_N1.csv")
        else:
            aux_df = consolidar_archivo(ConsolidadoFija_N1, extension="csv")

            aux_df = generar_fields_blank(aux_df, ConsolidadoFija_N1)
            aux_df["tmp_aux_fk"] = aux_df["telefono"]+aux_df["CanalId"]+aux_df["Ruc"]
            aux_df = aux_df.drop_duplicates(subset=['tmp_aux_fk'])

            df = pd.merge(df, aux_df[['tmp_aux_fk', 'FechaAlta']], left_on='tmp_fk', right_on='tmp_aux_fk', how='left')

            df['FechaTx'] = df['FechaTx'].fillna(df['FechaAlta'])

            df.drop(['tmp_aux_fk','FechaAlta'], axis=1, inplace=True)

        
        if not validar_estructura_archivo(ConsolidadoFija_N2, extension="csv"):
            print("No se agrupo el archivo ConsolidadoFija_N2.csv")
        else:
            aux_df = consolidar_archivo(ConsolidadoFija_N2, extension="csv")

            aux_df = generar_fields_blank(aux_df, ConsolidadoFija_N2)
            aux_df["tmp_aux_fk"] = aux_df["telefono"]+aux_df["CanalId"]+aux_df["Ruc"]
            aux_df = aux_df.drop_duplicates(subset=['tmp_aux_fk'])

            df = pd.merge(df, aux_df[['tmp_aux_fk', 'FechaAlta']], left_on='tmp_fk', right_on='tmp_aux_fk', how='left')

            df['FechaTx'] = df['FechaTx'].fillna(df['FechaAlta'])

            df.drop(['tmp_aux_fk','FechaAlta'], axis=1, inplace=True)

        if not validar_estructura_archivo(ConsolidadoFija_N3, extension="csv"):
            print("No se agrupo el archivo ConsolidadoFija_N3.csv")
        else:
            aux_df = consolidar_archivo(ConsolidadoFija_N3, extension="csv")

            aux_df = generar_fields_blank(aux_df, ConsolidadoFija_N3)
            aux_df["tmp_aux_fk"] = aux_df["telefono"]+aux_df["CanalId"]+aux_df["Ruc"]
            aux_df = aux_df.drop_duplicates(subset=['tmp_aux_fk'])

            df = pd.merge(df, aux_df[['tmp_aux_fk', 'FechaAlta']], left_on='tmp_fk', right_on='tmp_aux_fk', how='left')

            df['FechaTx'] = df['FechaTx'].fillna(df['FechaAlta'])

            df.drop(['tmp_aux_fk','FechaAlta'], axis=1, inplace=True)
        
        # Generando el campo default para FechaTx
        df.fillna({'FechaTx':'01/01/1990'}, inplace=True) 
        # df['FechaTx'].fillna('01/01/1990', inplace=True) 
        df['FechaTx'] = pd.to_datetime(df['FechaTx'])

        # Generando los campos fechacarga y periodocarga
        df['fechacarga'] = df['FechaBajatx'] + pd.DateOffset(months=1)
        df['fechacarga'] = df['fechacarga'].apply(lambda x: x.replace(day=15))
        df['periodocarga'] = df['fechacarga'].dt.strftime('%Y%m')

        # Generando el campo Mes
        df['Mes'] = df['FechaTx'].dt.strftime('%Y%m')
        
        # Generando el campo DiasFeAltaFeBaja
        df["DiasFeAltaFeBaja"] = (df['FechaBajatx'] - df['FechaTx']).dt.days

        # Generando el campo Canal
        mapeo_segmento = {
                "22": "Retenciones",
                "26": "Agencias Retenciones",
                "48":"Retenciones Negocios",
                "50":"Retenciones Canales Escritos"
            }

        df = df.assign(Canal=df['CanalIdNuevo'].map(mapeo_segmento).fillna(""))

        # Generando el campo Grupo
        mapeo_segmento = {
                "20414989277": "ATENTO",
                "20520596233": "STRATTON PERU S.A.C",
                "20601970466":"SERVICIOS ESPECIALIZADOS EN GESTION DE USUARIOS E.I.R.L.",
                "20515056468":"GLOBAL SALES SOLUTION"
            }

        df = df.assign(Grupo=df['Ruc'].map(mapeo_segmento).fillna(""))


        

        return df