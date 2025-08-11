from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_ConsolidadoFija():

    ConsolidadoFija = formato.grupo_03.ConsolidadoFija

    df_01 = agrupar_avanzados() 
    df_02 = agrupar_retenciones_bajas()
    df_03 = agrupar_retenciones_migras()
    df_04 = agrupar_Reporte_CMS()
    df_05 = agrupar_Decos_Adicionales()

    # Concatenando df
    df = pd.concat([df_01, df_02,df_03,df_04,df_05], axis=0)
    
    if df is not None:
       
        df[['dsIntencion', 'dsGestionRetenciones', 'ResultadoFinal']] = df[['dsIntencion', 'dsGestionRetenciones', 'ResultadoFinal']].apply(lambda x: x.str.upper())
        
        # Ordenando el dataframe
        df = df.reindex(columns=ConsolidadoFija["order_import"]) 
    
        exportar_csv(df, "ConsolidadoFija")

        crear_control_seguimiento(df, "ConsolidadoFija")

def agrupar_avanzados():

    avanzados = formato.grupo_03.avanzados

    if not validar_estructura_archivo(avanzados):
        print("No se agrupo el archivo avanzados")

    else:
        df = consolidar_archivo(avanzados)

        # Generando columnas duplicadas
        df = generate_duplicated_fields(df, avanzados)

        # Generando nuevas columnas
        df = generate_new_fields(df, avanzados)

        # Transformando los encabezados
        df.rename(columns=avanzados["structure_final"], inplace=True)
        
        
        # Normalizando la data
        df = generar_fields_0(df, avanzados)
        df = generar_fields_na(df, avanzados)

        # Generando el campo fechacarga
        df['periodocarga'] = pd.to_datetime(df['periodocarga'], format='%Y%m')

        df['fechacarga'] = df['periodocarga'].apply(lambda x: x.replace(day=15))
        df['periodocarga'] = df['periodocarga'].dt.strftime('%Y%m')
 
        # Generando el campo TipoCalculo
      
        condiciones = [
        (df['TipoProductoId'] == "17") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "19") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "20") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "21") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "22") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "24") & (df['OpComercialId'] == "1"),
        (df['TipoProductoId'] == "21") & (df['OpComercialId'] == "2") & (df['OperacionComercial'] == "UP GRADE DATOS / REDES"),
        (df['TipoProductoId'] == "20") & (df['OpComercialId'] == "2") & (df['OperacionComercial'] == "UP GRADE DATOS / REDES")
        ]

        opciones = [
            "ALTA SOLUCIONES DE VOZ",
            "ALTA OTRAS SOLUCIONES",
            "ALTA REDES",
            "ALTA DATOS",
            "ALTA CONECTIVIDAD AVANZADA",
            "ALTA CENTRALES",
            "MIGRACION DATOS - UPGRADE",
            "MIGRACION DATOS - UPGRADE"
        ]

        new_column = pd.Series(np.select(condiciones, opciones, default=''), name='TipoCalculo')
        df = pd.concat([df, new_column], axis=1)

        
        # Generando el campo SEGMENTOFINAL
        maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

        if not validar_estructura_archivo(maestrasegmentonegociosfija, extension="txt"):
            print("No se genero el archivo seg_neg.txt para su consulta")

        else:
            aux_df = consolidar_archivo(maestrasegmentonegociosfija, extension="txt")
            aux_df.dropna(subset=['RUC'], inplace=True)

            df = pd.merge(df, aux_df[['RUC', 'SEGMENTO']],
                  left_on='TipoCartera', right_on='RUC', how='left')
            
            df.drop(['RUC'], axis=1, inplace=True)

            df.rename(columns={'SEGMENTO': 'SEGMENTOFINAL'}, inplace=True)

            mapeo_segmento = {
                "ALTO_VALOR_LIMA": "ALTO VALOR LIMA",
                "NEGOCIOS_PREMIUM_LIMA": "NEGOCIOS PREMIUM LIMA"
            }

            df = df.assign(SEGMENTOFINAL=df['SEGMENTOFINAL'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))

            # Generando el campo SegmentoReal
            mapeo_segmento = {
                "ALTO VALOR LIMA": "NPP",
                "NEGOCIOS PREMIUM LIMA": "NPP"
            }

            df = df.assign(SegmentoReal=df['SEGMENTOFINAL'].map(mapeo_segmento).fillna("RESIDENCIAL"))

            # Generando el campo SEGMENTOAGRUPACION
            mapeo_segmento = {
                "ALTO VALOR LIMA": "NEGOCIOS ALTO VALOR",
                "NEGOCIOS PREMIUM LIMA": "NEGOCIOS MEDIO VALOR"
            }

            df = df.assign(SEGMENTOAGRUPACION=df['SEGMENTOFINAL'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))

            # Generando el campo DentroSegmento
            mapeo_segmento = {
                "ALTO VALOR LIMA": "1",
                "NEGOCIOS PREMIUM LIMA": "2"
            }


            df = df.assign(DentroSegmento=df['SEGMENTOFINAL'].map(mapeo_segmento).fillna("0"))

            ConsolidadoFija = formato.grupo_03.ConsolidadoFija

            # Generando el hash 
            df['FechaAlta'] = df['FechaAlta'].dt.strftime('%d/%m/%Y')
            df = generar_hash(df, ConsolidadoFija)
            df.rename(columns={"idHash":"IdHash"}, inplace = True)
            df['FechaRegistro'] = pd.to_datetime(df['FechaRegistro'])

        return df


def agrupar_retenciones_bajas():

    retenciones_bajas = formato.grupo_03.retenciones_bajas

    if not validar_estructura_archivo(retenciones_bajas, extension="txt",delimiter='\t'):
        print("No se agrupo el archivo retenciones_bajas")

    else:
        df = consolidar_archivo(retenciones_bajas, extension="txt",delimiter='\t')

        # Generando columnas duplicadas
        df = generate_duplicated_fields(df, retenciones_bajas)

        # Generando nuevas columnas
        df = generate_new_fields(df, retenciones_bajas)

        # Transformando el campo RESULTADO_ARPU
        mapeo_segmento = {
            "MIGRA DUO A MONO": "RETEN DUO A NAKED",
            "MIGRA TRIO A DUO": "RETEN TRIO A DUO"
        }
        
        # df['RESULTADO_ARPU'] = df['RESULTADO_ARPU'].map(mapeo_segmento).fillna(df['RESULTADO_ARPU'])
        df = df.assign(RESULTADO_ARPU=df['RESULTADO_ARPU'].map(mapeo_segmento).fillna(df['RESULTADO_ARPU']))

        # Transformando los encabezados
        df.rename(columns=retenciones_bajas["structure_final"], inplace=True)
          
        # Normalizando la data
        df = generar_fields_0(df, retenciones_bajas)

        # Generando el campo fechacarga y periodocarga       
        df['fechacarga'] = df['FechaAlta'] + pd.DateOffset(months=1)
        df['fechacarga'] = df['fechacarga'].apply(lambda x: x.replace(day=15))

        df['periodocarga'] = df['fechacarga'].dt.strftime('%Y%m')
        df['FechaAlta'] = pd.to_datetime(df['FechaAlta'])

        
        
        # Generando el campo xxCanal
        mapeo_segmento = {
                "22": "Retenciones",
                "26": "Agencia Retencion",
                "48":"Retenciones Negocios",
                "50":"Retenciones Canales Escritos"
            }

        # df['xxCanal'] = df['CanalId'].map(mapeo_segmento).fillna("")
        df = df.assign(xxCanal=df['CanalId'].map(mapeo_segmento).fillna(""))

        # Generando el campo Familia
        mapeo_segmento = {
                "Mono Linea": "MONO",
                "Naked +SIMPLE": "MONO",
                "MonoTv":"MONO",
                "Mono TV":"MONO",
                "Duos BA": "DUO",
                "Duos DTH": "DUO",
                "Duo BA":"DUO",
                "Duo TV":"DUO",
                "Duos TV+BA":"DUO",
                "Duo BA+TV":"DUO",
                "Duos CATV":"DUO",
                "Trios CATV":"TRIO",
                "Trio":"TRIO",
                "Trios DTH":"TRIO"
            }

     
        df = df.assign(Familia=df['Producto'].map(mapeo_segmento).fillna(""))

        condiciones = [
        (df['productoiddestino'] == "RET") & (df['ResultadoFinal'] == "BAJA COMPONENTE")
        ]

        opciones = [
            "RETENCIONES POR BAJA COMPONENTE"
        ]

        new_column = pd.Series(np.select(condiciones, opciones, default='RETENCIONES POR ARPU'), name='TipoCalculo')
        df = pd.concat([df, new_column], axis=1)


        # Generando el campo Familia
        mapeo_segmento = {
                "RESIDENCIAL": "RESIDENCIAL",
                "NEGOCIOS": "NPP",
                "NEGOCIOS MASIVO":"NEGOCIOS MASIVO"
            }

        # df['SegmentoReal'] = df['xxSubGrupo'].map(mapeo_segmento).fillna("")
        df = df.assign(SegmentoReal=df['xxSubGrupo'].map(mapeo_segmento).fillna(""))

        # Generando el campo SEGMENTOFINAL
        mapeo_segmento = {
                "RESIDENCIAL": "RESIDENCIAL VALOR",
                "NEGOCIOS": "RESIDENCIAL VALOR",
                "NEGOCIOS MASIVO":"NEGOCIOS MASIVO"
            }

        # df['SEGMENTOFINAL'] = df['xxSubGrupo'].map(mapeo_segmento).fillna("")
        df = df.assign(SEGMENTOFINAL=df['xxSubGrupo'].map(mapeo_segmento).fillna(""))

        # Generando el campo SEGMENTOAGRUPACION
        df['SEGMENTOAGRUPACION'] = df['SEGMENTOFINAL']

        # Generando el campo dsSubProducto
        mapeo_segmento = {
                "BAJA COMPONENTE": "BAJA COMPONENTE",
                "MIGRA TRÍO A MONO": "BAJA POR ARPU",
                "SUSPENSION":"BAJA POR ARPU",
                "RETEN TRIO A DUO":"BAJA POR ARPU",
                "BAJA TOTAL": "BAJA POR ARPU",
                "MANTIENE ARPU": "BAJA POR ARPU",
                "Mantiene ARPU": "BAJA POR ARPU",
                "CAMBIA ARPU":"BAJA POR ARPU",
                "Cambia ARPU":"BAJA POR ARPU",
                "RETEN DUO A NAKED":"BAJA POR ARPU",
                "MIGRA TRIO A MONO":"BAJA POR ARPU"
            }

        df = df.assign(dsSubProducto=df['ResultadoFinal'].map(mapeo_segmento).fillna(""))

        # Generando el hash 
        df['FechaAlta'] = df['FechaAlta'].dt.strftime('%d/%m/%Y')
        df = generar_hash(df, retenciones_bajas)
        df.rename(columns={"idHash":"IdHash"}, inplace = True)
 
        df = df.drop_duplicates(subset=['IdHash'])
        df['FechaRegistro'] = pd.to_datetime(df['FechaRegistro'])
        return df


def agrupar_retenciones_migras():

    retenciones_migras = formato.grupo_03.retenciones_migras

    if not validar_estructura_archivo(retenciones_migras, extension="txt",delimiter='\t'):
        print("No se agrupo el archivo retenciones_migras")

    else:
        df = consolidar_archivo(retenciones_migras, extension="txt",delimiter='\t')

        # Generando columnas duplicadas
        df = generate_duplicated_fields(df, retenciones_migras)

        # Generando nuevas columnas
        df = generate_new_fields(df, retenciones_migras)

        # Transformando los encabezados
        df.rename(columns=retenciones_migras["structure_final"], inplace=True)
          
        # Normalizando la data
        df = generar_fields_0(df, retenciones_migras)

        # Generando el campo fechacarga y periodocarga
        df['fechacarga'] = df['FechaAlta'] + pd.DateOffset(months=1)
        df['fechacarga'] = df['fechacarga'].apply(lambda x: x.replace(day=15))
        df['periodocarga'] = df['fechacarga'].dt.strftime('%Y%m')
        df['FechaAlta'] = pd.to_datetime(df['FechaAlta'])
        

        # Generando el campo CanalId
        condiciones = [
        (df['xxSubGrupo'] == "NEGOCIOS") ,
        (df['nuComisionable'].isin(['0', '1'])),
        (df['nuComisionable'].isin(['2', '3'])),
        (df['nuComisionable'].isin(['4', '5']))  
        ]

        opciones = [
            "48",
            "22",
            "50",
            "68"
        ]

        new_column = pd.Series(np.select(condiciones, opciones, default=''), name='CanalId')
        df = pd.concat([df, new_column], axis=1)
        df['CanalId'] = df['CanalId'].astype(str)

        # Generando el campo xxCanal
        mapeo_segmento = {
                "22": "Retenciones",
                "26": "Agencias Retenciones",
                "48":"Retenciones Negocios",
                "50":"Retenciones Canales Escritos",
                "68" :"Retenciones Blindaje"
            }

    
        df = df.assign(xxCanal=df['CanalId'].map(mapeo_segmento).fillna(""))

        # Generando el campo Familia
        mapeo_segmento = {
                "MONO LINEA": "MONO",
                "NAKED +SIMPLE": "MONO",
                "MONOTV":"MONO",
                "MONO TV":"MONO",
                "DUOS BA": "DUO",
                "DUOS DTH": "DUO",
                "DUO BA":"DUO",
                "DUO TV":"DUO",
                "DUOS TV+BA":"DUO",
                "DUO BA+TV":"DUO",
                "DUOS CATV":"DUO",
                "TRIOS CATV":"TRIO",
                "TRIO":"TRIO",
                "TRIOS DTH":"TRIO"
            }

        # df['Familia'] = df['Producto'].map(mapeo_segmento).fillna("")
        df = df.assign(Familia=df['Producto'].map(mapeo_segmento).fillna(""))

        # Generando el campo TipoCalculo

        condiciones = [
            (df["productoiddestino"] == "RET") & (df["ResultadoFinal"]=="BAJA COMPONENTE")
        ]

        opciones = ["RETENCIONES POR BAJA COMPONENTE"]

        new_column = pd.Series(np.select(condiciones, opciones, default ="RETENCIONES POR ARPU"), name="TipoCalculo")

        df = pd.concat([df, new_column], axis = 1)
        

        # Generando el campo SegmentoReal
        mapeo_segmento = {
                "RESIDENCIAL": "RESIDENCIAL",
                "NEGOCIOS": "NPP",
                "NEGOCIOS MASIVO":"NEGOCIOS MASIVO"
            }

        # df['SegmentoReal'] = df['xxSubGrupo'].map(mapeo_segmento).fillna("")
        df = df.assign(SegmentoReal=df['xxSubGrupo'].map(mapeo_segmento).fillna(""))

        # Generando el campo SEGMENTOFINAL
        mapeo_segmento = {
                "RESIDENCIAL": "RESIDENCIAL VALOR",
                "NEGOCIOS": "RESIDENCIAL VALOR",
                "NEGOCIOS MASIVO":"NEGOCIOS MASIVO"
            }

        # df['SEGMENTOFINAL'] = df['xxSubGrupo'].map(mapeo_segmento).fillna("")
        df = df.assign(SEGMENTOFINAL=df['xxSubGrupo'].map(mapeo_segmento).fillna(""))

        # Generando el campo SEGMENTOAGRUPACION
        df['SEGMENTOAGRUPACION'] = df['SEGMENTOFINAL']

        # Generando el campo dsSubProducto
        mapeo_segmento = {
                "Up": "MIGRACION POR ARPU",
                "Down": "MIGRACION POR ARPU",
                "Mantiene":"MIGRACION POR ARPU"
            }

        # df['dsSubProducto'] = df['ResultadoFinal'].map(mapeo_segmento).fillna("")
        df = df.assign(dsSubProducto=df['ResultadoFinal'].map(mapeo_segmento).fillna(""))

        # Generando el hash 
        df['FechaAlta'] = df['FechaAlta'].dt.strftime('%d/%m/%Y')
        df = generar_hash(df, retenciones_migras)
        df.rename(columns={"idHash":"IdHash"}, inplace = True)

        df = df.drop_duplicates(subset=['IdHash'])
        df['FechaRegistro'] = pd.to_datetime(df['FechaRegistro'])

        df["dsIntencion"] = df["dsIntencion"].apply(lambda x: unidecode(x))

        return df



def agrupar_Reporte_CMS():

    Reporte_CMS = formato.grupo_03.ALTAS
    Playas = formato.grupo_03.PLAYAS

    if not validar_estructura_archivo(Reporte_CMS, extension="txt",delimiter='\t') or not validar_estructura_archivo(Playas, extension="txt",delimiter='\t'):
        if not validar_estructura_archivo(Playas, extension="txt",delimiter='\t'):
            print("No se agrupo el archivo Playas.txt")       
        else:
            print("No se agrupo el archivo Altas.txt")  
    else:
        df_01 = consolidar_archivo(Reporte_CMS, extension="txt", delimiter='\t')
        df_02 = consolidar_archivo(Playas, extension="txt", delimiter='\t')
        

        dfs = [df for df in [df_01, df_02] if df is not None]

        if dfs:
            df = pd.concat(dfs, axis=0)
            
            # Generando columnas duplicadas
            df = generate_duplicated_fields(df, Reporte_CMS)

            # Generando nuevas columnas
            df = generate_new_fields(df, Reporte_CMS)

            # Transformando los encabezados
            df.rename(columns=Reporte_CMS["structure_final"], inplace=True)

            # Generando el campo fechacarga y periodocarga
            df['fechacarga'] = df['FechaAlta'].apply(lambda x: x.replace(day=15))
            df['periodocarga'] = df['FechaAlta'].dt.strftime('%Y%m')
            df['FechaAlta'] = pd.to_datetime(df['FechaAlta'])
           
            
            
            # Generando lógica Oferta_premium_sva_Res
            Oferta_premium_sva_Res = formato.grupo_03.Oferta_premium_sva_Res

            if not validar_estructura_archivo(Oferta_premium_sva_Res):
                print("No se genero el archivo Oferta_premium_sva_Res.xlsx para su consulta")

            else:
                aux_df = consolidar_archivo(Oferta_premium_sva_Res)

                aux_df.dropna(subset=['LLAVE'], inplace=True)

                # Generando llave temporal para cruzar con Oferta_premium_sva_Res
                df = generar_fields_blank(df, Reporte_CMS)
                df["tmp_fk"] = df["tipreq"]+df["codmotv"]+df["Observacion"]

                # Extrayendo valores de Oferta_premium_sva_Res según la LLAVE
                df = pd.merge(df, aux_df, left_on='tmp_fk', right_on="LLAVE", how='left')

                df.rename(columns=Oferta_premium_sva_Res["structure_final"], inplace=True)
                df = generate_duplicated_fields(df, Oferta_premium_sva_Res)
                df = generar_fields_na(df, Oferta_premium_sva_Res)

                # Eliminado columnas extras
                df.drop(['LLAVE', 'tmp_fk'], axis=1, inplace=True)

                

            # Generando lógica pdv_RES
            pdv_RES = formato.grupo_03.pdv_RES
            pdv_RES_CMS_CATV = formato.grupo_03.pdv_RES_CMS_CATV
            pdv_RES_CMS_DTH = formato.grupo_03.pdv_RES_CMS_DTH

            if not validar_estructura_archivo(pdv_RES):
                print("No se genero el archivo pdv_RES.xlsx para su consulta")

            else:
                aux_df_01 = consolidar_archivo(pdv_RES_CMS_CATV)
                aux_df_02 = consolidar_archivo(pdv_RES_CMS_DTH)

                # Eliminar filas con valores nulos en las columnas de interés
                aux_df_01.dropna(subset=['CMS_CATV'], inplace=True)
                aux_df_02.dropna(subset=['CMS_DTH'], inplace=True)

                # Cruzando llaves
                df = pd.merge(df, aux_df_01, left_on='VendedorCMSId', right_on='CMS_CATV', how='left')
                df = pd.merge(df, aux_df_02, left_on='VendedorCMSId', right_on='CMS_DTH', how='left')

                # Aplicar lógicas de PVD
                columns_to_merge = ['CanalId', 'RUC', 'RAZON_SOCIAL', 'SEGMENTO', 'CANAL_COMERCIAL', 'GRUPO', 'SUBGRUPO', 'ZONAL']
                # for col in columns_to_merge:
                #     df[col] = df[f'{col}_x'].fillna(df[f'{col}_y'])
                df[columns_to_merge] = df[[f'{col}_x' for col in columns_to_merge]].fillna(df[[f'{col}_y' for col in columns_to_merge]])

                # Eliminar columnas extras resultado del merge
                columns_to_drop = [f'{col}_x' for col in columns_to_merge] + [f'{col}_y' for col in columns_to_merge] + ['CMS_CATV', 'CMS_DTH']
                df.drop(columns=columns_to_drop, inplace=True)

                df.rename(columns=pdv_RES["structure_final"], inplace=True)
                df = generate_duplicated_fields(df, pdv_RES)

            
            # Generando lógica Bachero
            Bachero = formato.grupo_03.Bachero

            if not validar_estructura_archivo(Bachero, extension="txt", delimiter='‰'):
                print("No se genero el archivo Bachero.txt para su consulta")

            else:
                aux_df = consolidar_archivo(Bachero, extension="txt", delimiter='‰')

                aux_df.rename(columns=Bachero["structure_final"], inplace=True)
    
                # Eliminar filas con valores nulos en las columnas de interés
                aux_df.dropna(subset=['Codreq'], inplace=True)
                
                # Cruzando llaves
                df = pd.merge(df, aux_df[['DniCliente', 'TipoCartera', 'Codreq']],
                        left_on='peticion', right_on="Codreq", how='left')

                # Creando el campo TipoCliente
                mapeo_tipo_cliente = {
                    '10': 'RUC10',
                    '15': 'RUC15',
                    '17': 'RUC17',
                    '20': 'RUC20'
                }

                # df['TipoCliente'] = df['TipoCartera'].str[:2].map(mapeo_tipo_cliente).fillna('DNI')}
                df['TipoCartera'] = df['TipoCartera'].astype(str)
                TipoCliente = df['TipoCartera'].apply(lambda x: mapeo_tipo_cliente.get(x[:2], 'DNI'))
                df = pd.concat([df, TipoCliente.rename('TipoCliente')], axis=1)

                # Eliminando la llave temporal
                df.drop(['Codreq'], axis=1, inplace=True)
                
            # Generando el campo SegCliente
            maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

            if not validar_estructura_archivo(maestrasegmentonegociosfija, extension="txt"):
                print("No se genero el archivo seg_neg.txt para su consulta")

            else:
                aux_df = consolidar_archivo(maestrasegmentonegociosfija, extension="txt")
                aux_df.dropna(subset=['RUC'], inplace=True)

                df = pd.merge(df, aux_df[['RUC', 'SEGMENTO']],
                    left_on='TipoCartera', right_on='RUC', how='left')
                
                df.drop(['RUC'], axis=1, inplace=True)

                df.rename(columns={'SEGMENTO': 'SegCliente'}, inplace=True)


            # Generando el campo Observacion2

            condiciones = [
                (df['Estado'] != 'COMPLETADO'),
                df['VendedorCMSId'].isna(),
                df['CanalId'].isna(),
                df['CanalId'].isin(['22', '26', '48', '50']),
                df['TipoProductoId'].isna(),
                (df['PagoOferta'] == "0")
            ]

            opciones = [
                'NO PROCEDE - REGISTRO NO LIQUIDADO',
                'NO PROCEDE - CANAL NO IDENTIFICADO',
                'NO PROCEDE - CANAL NO IDENTIFICADO',
                'NO PROCEDE - CANAL RETENCIONES',
                'NO PROCEDE - NO SE IDENTIFICA PRODUCTO',
                'NO PROCEDE - PRODUCTO NO ACTIVO EN CATÁLOGO'
            ]

            new_column = pd.Series(np.select(condiciones, opciones, default=''), name='Observacion2')
            df = pd.concat([df, new_column], axis=1)
            df['Observacion2'] = df['Observacion2'].fillna('N/A')



            # Generando el campo Speedy
            mapeo_tipo_calculo = {
                ("2", "1"): 'A',
                ("2", "2"): 'M'
            }

            # df['Speedy'] = df.apply(lambda row: mapeo_tipo_calculo.get((row['TipoProductoId'], row['OpComercialId']), ''), axis=1)

            mapping_data = df.apply(lambda row: mapeo_tipo_calculo.get((row['TipoProductoId'], row['OpComercialId']), ''), axis=1)
            df = pd.concat([df, mapping_data.rename('Speedy')], axis=1)

            # Generando el campo Cable
            mapeo_tipo_calculo = {
                ("4", "1"): 'A',
                ("5", "1"): 'A',
                ("4", "2"): 'M',
                ("5", "2"): 'M'
            }

            # df['Cable'] = df.apply(lambda row: mapeo_tipo_calculo.get((row['TipoProductoId'], row['OpComercialId']), ''), axis=1)
            mapping_data = df.apply(lambda row: mapeo_tipo_calculo.get((row['TipoProductoId'], row['OpComercialId']), ''), axis=1)
            df = pd.concat([df, mapping_data.rename('Cable')], axis=1)

            # Generando el campo TipoCalculo
            condiciones = [
            (df['TipoProductoId'] == "2") & (df['OpComercialId'] == "1"),
            (df['TipoProductoId'] == "4") & (df['OpComercialId'] == "1") & (df['codctgcli'] != "GR"),
            (df['TipoProductoId'] == "4") & (df['OpComercialId'] == "1") & (df['codctgcli'] == "GR"),
            (df['TipoProductoId'] == "4") & (df['OpComercialId'] == "1") & (df['productoiddestino'] == "BAL"),
            (df['TipoProductoId'] == "4") & (df['OpComercialId'] == "2"),
            (df['TipoProductoId'] == "4") & (df['OpComercialId'] == "4"),
            (df['TipoProductoId'] == "5") & (df['OpComercialId'] == "1") & (df['codctgcli'] != "GR"),
            (df['TipoProductoId'] == "5") & (df['OpComercialId'] == "1") & (df['codctgcli'] == "GR"),
            (df['TipoProductoId'] == "5") & (df['OpComercialId'] == "2"),
            (df['TipoProductoId'] == "5") & (df['OpComercialId'] == "4"),
            (df['TipoProductoId'] == "9") & (df['OpComercialId'] == "1")
            ]

            opciones = [
                "ALTA SPEEDY",
                "ALTA CABLE CATV",
                "ALTA CABLE CATV GC",
                "ALTA MOVISTAR TV PLAYAS",
                "MIGRACION CABLE CATV",
                "RENOVACION TV PLAYA CATV",
                "ALTA CABLE DTH",
                "ALTA CABLE DTH GC",
                "MIGRACION CABLE DTH",
                "RENOVACION TV PLAYA DTH",
                "ALTA PREMIUM CABLE"
            ]

            # df['TipoCalculo'] = np.select(condiciones, opciones, default='')

            new_column = pd.Series(np.select(condiciones, opciones, default=''), name='TipoCalculo')
            df = pd.concat([df, new_column], axis=1)

            # Generar el campo SegmentoReal 
            mapeo_segmento = {
                    "ALTO_VALOR_LIMA": "NPP",
                    "NEGOCIOS_PREMIUM_LIMA": "NPP"
                }

            # df['SegmentoReal'] = df['SegCliente'].map(mapeo_segmento)
            # df['SegmentoReal'].fillna("RESIDENCIAL")
            df = df.assign(SegmentoReal=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL"))
            

            
            # Generar el campo SEGMENTOFINAL 
            mapeo_segmento = {
                    "ALTO_VALOR_LIMA": "ALTO VALOR LIMA",
                    "NEGOCIOS_PREMIUM_LIMA": "NEGOCIOS PREMIUM LIMA"
                }

            # df['SEGMENTOFINAL'] = df['SegCliente'].map(mapeo_segmento)
            # df['SEGMENTOFINAL'].fillna("RESIDENCIAL VALOR", inplace=True)

            df = df.assign(SEGMENTOFINAL=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))

            # Generar el campo SEGMENTOFINAL 
            mapeo_segmento = {
                    "ALTO_VALOR_LIMA": "NEGOCIOS ALTO VALOR",
                    "NEGOCIOS_PREMIUM_LIMA": "NEGOCIOS MEDIO VALOR"
                }

            # df['SEGMENTOAGRUPACION'] = df['SegCliente'].map(mapeo_segmento)
            # df['SEGMENTOAGRUPACION'].fillna("RESIDENCIAL VALOR")

            df = df.assign(SEGMENTOAGRUPACION=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))


            # Generar el campo DentroSegmento 
            mapeo_segmento = {
                    "ALTO_VALOR_LIMA": "1",
                    "NEGOCIOS_PREMIUM_LIMA": "2"
                }

            # df['DentroSegmento'] = df['SegCliente'].map(mapeo_segmento)
            # df['DentroSegmento'].fillna("0") 

            df = df.assign(DentroSegmento=df['SegCliente'].map(mapeo_segmento).fillna("0"))

            # Generando el campo idMotivoNoComision
            # df.loc[df['Estado'] != 'COMPLETADO', 'idMotivoNoComision'] = 'MTV080'
            # df.loc[df['VendedorCMSId'].isna(), 'idMotivoNoComision'] = 'MTV067'
            # df.loc[df['CanalId'].isna(), 'idMotivoNoComision'] = 'MTV067'
            # df.loc[df['CanalId'].isin(['22', '26', '48', '50']), 'idMotivoNoComision'] = 'MTV403'
            # df.loc[df['TipoProductoId'].isna(), 'idMotivoNoComision'] = 'MTV070'
            # df.loc[df['PagoOferta'] == "0", 'idMotivoNoComision'] = 'MTV402'
            # df['idMotivoNoComision'].fillna('N/A', inplace=True)

            condiciones = [
            (df['Estado'] != 'COMPLETADO'),
            (df['VendedorCMSId'].isna()),
            (df['CanalId'].isna()),
            (df['CanalId'].isin(['22', '26', '48', '50'])),
            (df['TipoProductoId'].isna()),
            (df['PagoOferta'] == "0")
            ]

            opciones = [
                "MTV080",
                "MTV067",
                "MTV067",
                "MTV090",
                "MTV070",
                "MTV002"
            ]

            new_column = pd.Series(np.select(condiciones, opciones, default=''), name='idMotivoNoComision')
            df = pd.concat([df, new_column], axis=1)

            df.fillna({'idMotivoNoComision':'N/A'}, inplace=True) 
            # df['idMotivoNoComision'].fillna('N/A', inplace=True)

            # Generar el campo EstadoCarga 
            df['EstadoCarga'] = df['idMotivoNoComision'].apply(lambda x: 1 if x == 'N/A' else 0)

            ConsolidadoFija = formato.grupo_03.ConsolidadoFija

            # Generando el hash 
            df['FechaAlta'] = df['FechaAlta'].dt.strftime('%d/%m/%Y')
            df = generar_hash(df, ConsolidadoFija)
            df.rename(columns={"idHash":"IdHash"}, inplace = True)

            df = df.drop_duplicates(subset=['IdHash'])
            df['FechaRegistro'] = pd.to_datetime(df['FechaRegistro'])
            return df


def agrupar_Decos_Adicionales():

    Decos_Adicionales = formato.grupo_03.Decos_Adicionales

    if not validar_estructura_archivo(Decos_Adicionales, extension="csv"):
        print("No se agrupo el archivo Decos_Adicionales")

    else:
        df = consolidar_archivo(Decos_Adicionales, extension="csv")




        # Generando columnas duplicadas
        df = generate_duplicated_fields(df, Decos_Adicionales)

        # Generando nuevas columnas
        df = generate_new_fields(df, Decos_Adicionales)

        # Transformando los encabezados
        df.rename(columns=Decos_Adicionales["structure_final"], inplace=True)

        # Generando el campo fechacarga y periodocarga
        df['fechacarga'] = df['FechaAlta'].apply(lambda x: x.replace(day=15))
        df['periodocarga'] = df['FechaAlta'].dt.strftime('%Y%m')
        df['FechaAlta'] = pd.to_datetime(df['FechaAlta'])
        df['FechaRegistro'] = pd.to_datetime(df['FechaRegistro'])
        
        # Generando lógica Oferta_premium_sva_Res
        Oferta_premium_sva_Res = formato.grupo_03.Oferta_premium_sva_Res

        if not validar_estructura_archivo(Oferta_premium_sva_Res):
            print("No se genero el archivo Oferta_premium_sva_Res.xlsx para su consulta")

        else:
            aux_df = consolidar_archivo(Oferta_premium_sva_Res)

            aux_df.dropna(subset=['LLAVE'], inplace=True)

            # Generando llave temporal para cruzar con Oferta_premium_sva_Res
            df = generar_fields_blank(df, Decos_Adicionales)
            df["tmp_fk"] = df["tipreq"]+df["codmotv"]+df["Observacion"]

            # Extrayendo valores de Oferta_premium_sva_Res según la LLAVE
            df = pd.merge(df, aux_df, left_on='tmp_fk', right_on="LLAVE", how='left')

            df.rename(columns=Oferta_premium_sva_Res["structure_final"], inplace=True)
            df = generate_duplicated_fields(df, Oferta_premium_sva_Res)
            df = generar_fields_na(df, Oferta_premium_sva_Res)

            # Eliminado columnas extras
            df.drop(['LLAVE', 'tmp_fk'], axis=1, inplace=True)

        # Generando lógica pdv_RES
        pdv_RES = formato.grupo_03.pdv_RES
        pdv_RES_CMS_CATV = formato.grupo_03.pdv_RES_CMS_CATV
        pdv_RES_CMS_DTH = formato.grupo_03.pdv_RES_CMS_DTH

        if not validar_estructura_archivo(pdv_RES):
            print("No se genero el archivo pdv_RES.xlsx para su consulta")

        else:
            aux_df_01 = consolidar_archivo(pdv_RES_CMS_CATV)
            aux_df_02 = consolidar_archivo(pdv_RES_CMS_DTH)

            # Eliminar filas con valores nulos en las columnas de interés
            aux_df_01.dropna(subset=['CMS_CATV'], inplace=True)
            aux_df_02.dropna(subset=['CMS_DTH'], inplace=True)

            # Cruzando llaves
            df = pd.merge(df, aux_df_01, left_on='VendedorCMSId', right_on='CMS_CATV', how='left')
            df = pd.merge(df, aux_df_02, left_on='VendedorCMSId', right_on='CMS_DTH', how='left')

            # Aplicar lógicas de PVD
            columns_to_merge = ['CanalId', 'RUC', 'RAZON_SOCIAL', 'SEGMENTO', 'CANAL_COMERCIAL', 'GRUPO', 'SUBGRUPO', 'ZONAL']
            df[columns_to_merge] = df[[f'{col}_x' for col in columns_to_merge]].fillna(df[[f'{col}_y' for col in columns_to_merge]])
            # for col in columns_to_merge:
            #     df[col] = df[f'{col}_x'].fillna(df[f'{col}_y'])

            # Eliminar columnas extras resultado del merge
            columns_to_drop = [f'{col}_x' for col in columns_to_merge] + [f'{col}_y' for col in columns_to_merge] + ['CMS_CATV', 'CMS_DTH']
            df.drop(columns=columns_to_drop, inplace=True)

            df.rename(columns=pdv_RES["structure_final"], inplace=True)
            df = generate_duplicated_fields(df, pdv_RES)


            
        # Generando lógica Bachero
        Bachero = formato.grupo_03.Bachero

        if not validar_estructura_archivo(Bachero, extension="txt", delimiter='‰'):
            print("No se genero el archivo Bachero.txt para su consulta")

        else:
            aux_df = consolidar_archivo(Bachero, extension="txt", delimiter='‰')

            aux_df.rename(columns=Bachero["structure_final"], inplace=True)
            # aux_df = pd.read_csv(Bachero["file_path"],delimiter='‰', encoding='latin1', engine='python')
            
            # aux_df[['Codreq', 'Fecliq', 'DniCliente', 'TipoCartera', 'tipo doc', 'Peticion']] = aux_df['CodreqFecliqDNI clienteRUC clientetipo docPeticion'].str.split('', expand=True)

            # Eliminar filas con valores nulos en las columnas de interés
            aux_df.dropna(subset=['Codreq'], inplace=True)
            
            # Cruzando llaves
            df = pd.merge(df, aux_df[['DniCliente', 'TipoCartera', 'Codreq']],
                    left_on='peticion', right_on="Codreq", how='left')
                

            # Creando el campo TipoCliente
            mapeo_tipo_cliente = {
                '10': 'RUC10',
                '15': 'RUC15',
                '17': 'RUC17',
                '20': 'RUC20'
            }

            # df['TipoCliente'] = df['TipoCartera'].str[:2].map(mapeo_tipo_cliente).fillna('DNI')

            df['TipoCartera'] = df['TipoCartera'].astype(str)
            TipoCliente = df['TipoCartera'].apply(lambda x: mapeo_tipo_cliente.get(x[:2], 'DNI'))
            df = pd.concat([df, TipoCliente.rename('TipoCliente')], axis=1)

            # Eliminando la llave temporal
            df.drop(['Codreq'], axis=1, inplace=True)
            
        # Generando el campo SegCliente
        maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

        if not validar_estructura_archivo(maestrasegmentonegociosfija, extension="txt"):
            print("No se genero el archivo seg_neg.txt para su consulta")

        else:
            aux_df = consolidar_archivo(maestrasegmentonegociosfija, extension="txt")
            aux_df.dropna(subset=['RUC'], inplace=True)

            df = pd.merge(df, aux_df[['RUC', 'SEGMENTO']],
                  left_on='TipoCartera', right_on='RUC', how='left')
            
            df.drop(['RUC'], axis=1, inplace=True)

            df.rename(columns={'SEGMENTO': 'SegCliente'}, inplace=True)


        # Generando el campo Observacion2

        df.loc[df['Estado'] != 'COMPLETADO', 'Observacion2'] = 'NO PROCEDE - REGISTRO NO LIQUIDADO'
        df.loc[df['VendedorCMSId'].isna(), 'Observacion2'] = 'NO PROCEDE - CANAL NO IDENTIFICADO'
        df.loc[df['CanalId'].isna(), 'Observacion2'] = 'NO PROCEDE - CANAL NO IDENTIFICADO'
        df.loc[df['CanalId'].isin(['22', '26', '48', '50']), 'Observacion2'] = 'NO PROCEDE - CANAL RETENCIONES'
        df.loc[df['TipoProductoId'].isna(), 'Observacion2'] = 'NO PROCEDE - NO SE IDENTIFICA PRODUCTO'
        df.loc[df['PagoOferta'] == "0", 'Observacion2'] = 'NO PROCEDE - PRODUCTO NO ACTIVO EN CATÁLOGO'
        df.loc[df['Observacion2'].isna(), 'Observacion2'] = 'N/A'


        # Generando el campo TipoCalculo
        mapeo_tipo_calculo = {
            ("10", "1"): 'ALTA PUNTO ADICIONAL'
        }

        df['TipoCalculo'] = df.apply(lambda row: mapeo_tipo_calculo.get((row['TipoProductoId'], row['OpComercialId']), ''), axis=1)

        # Generar el campo SegmentoReal 
        mapeo_segmento = {
                "ALTO_VALOR_LIMA": "NPP",
                "NEGOCIOS_PREMIUM_LIMA": "NPP"
            }

        # df['SegmentoReal'] = df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL")
        df = df.assign(SegmentoReal=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL"))

        # Generar el campo SEGMENTOFINAL 
        mapeo_segmento = {
                "ALTO_VALOR_LIMA": "ALTO VALOR LIMA",
                "NEGOCIOS_PREMIUM_LIMA": "NEGOCIOS PREMIUM LIMA"
            }

        # df['SEGMENTOFINAL'] = df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR")
        df = df.assign(SEGMENTOFINAL=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))

        # Generar el campo SEGMENTOAGRUPACION 
        mapeo_segmento = {
                "ALTO_VALOR_LIMA": "NEGOCIOS ALTO VALOR",
                "NEGOCIOS_PREMIUM_LIMA": "NEGOCIOS MEDIO VALOR"
            }

        # df['SEGMENTOAGRUPACION'] = df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR")
        df = df.assign(SEGMENTOAGRUPACION=df['SegCliente'].map(mapeo_segmento).fillna("RESIDENCIAL VALOR"))

        # Generar el campo DentroSegmento 
        mapeo_segmento = {
                "ALTO_VALOR_LIMA": "1",
                "NEGOCIOS_PREMIUM_LIMA": "2"
            }

        # df['DentroSegmento'] = df['SegCliente'].map(mapeo_segmento).fillna("0")
        df = df.assign(DentroSegmento=df['SegCliente'].map(mapeo_segmento).fillna("0"))

        # Generando el campo idMotivoNoComision
        df.loc[df['Estado'] != 'COMPLETADO', 'idMotivoNoComision'] = 'MTV080'
        df.loc[df['VendedorCMSId'].isna(), 'idMotivoNoComision'] = 'MTV067'
        df.loc[df['CanalId'].isna(), 'idMotivoNoComision'] = 'MTV067'
        df.loc[df['CanalId'].isin(['22', '26', '48', '50']), 'idMotivoNoComision'] = 'MTV090'
        df.loc[df['TipoProductoId'].isna(), 'idMotivoNoComision'] = 'MTV070'
        df.loc[df['PagoOferta'] == "0", 'idMotivoNoComision'] = 'MTV002'
        df['idMotivoNoComision'].fillna('N/A', inplace=True)

        # Generar el campo EstadoCarga 
        df['EstadoCarga'] = df['idMotivoNoComision'].apply(lambda x: 1 if x == 'N/A' else 0)

        ConsolidadoFija = formato.grupo_03.ConsolidadoFija

        # Generando el hash 
        df['FechaAlta'] = df['FechaAlta'].dt.strftime('%d/%m/%Y')
        df = generar_hash(df, ConsolidadoFija)
        
        df.rename(columns={"idHash":"IdHash"}, inplace = True)

        return df