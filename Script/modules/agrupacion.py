
from modules.librerias import *


def consolidar_archivo(tmp_dictionary, extension = "xlsx", delimiter ="|", sheet_name=None):

    #Extrayendo las columnas de la estructura del formato
    cols = list(tmp_dictionary["structure_init"].keys())
    
    cols = cols + tmp_dictionary["structure_date"]

    #Transformando el flag si existe o no el archivo
    
    if extension == "xlsx":
        if sheet_name is None:
            df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                        parse_dates=tmp_dictionary["structure_date"])
        else:
            df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                        parse_dates=tmp_dictionary["structure_date"], sheet_name = sheet_name)
    else:
        df = pd.read_csv(tmp_dictionary["file_path"],sep=delimiter, usecols=cols, dtype=tmp_dictionary["structure_init"],
                    parse_dates=tmp_dictionary["structure_date"],dayfirst=True, engine='python')
        
    
    return df
    

def exportar_csv(df, archivo):
    # Exportando csv encoding='utf-8-sig'
    df.to_csv(f"..\\Output\\{archivo}.csv", sep='|', index=False, encoding='utf-8-sig', date_format='%d/%m/%Y')


def eliminar_archivos(ruta):
    # Eliminar archivos de una carpeta especifica

    for the_file in os.listdir(ruta):
        file_path = os.path.join(ruta, the_file)
        try:
            os.unlink(file_path)
        except Exception as e:
            print(e)



def crear_control_seguimiento(df, file):

    # obtener la fecha actual y la fecha del mes anterior
    today = generar_fechaActual()
    periodo = generar_PeriodoActual()

    # crear un dataframe con los datos solicitados
    df_tmp = pd.DataFrame({'Periodo': [periodo], 'Nombre de Fuente': [
                          file], 'Cantidad': [len(df)]}, dtype=str)

    
    print(df_tmp)
    print("_"*60)
    
    try:
        # Leer archivo de control
        existente = pd.read_csv(f"..\\Script\\control_carga_cognos.csv", dtype= {"Periodo":str, "Nombre de Fuente":str,"Cantidad":str},sep="|")
        # combinar los dataframes y eliminar cualquier registro duplicado

        # Concatenando df
        result = pd.concat([existente, df_tmp], axis=0)
        result = result.drop_duplicates(subset=['Periodo', 'Nombre de Fuente'], keep='last')
        
        # Actualizar el archivo de control
        result.to_csv(f"..\\Script\\control_carga_cognos.csv",
                    sep="|", index=False)
        
    except FileNotFoundError:
        # si el archivo no existe, simplemente guardar el dataframe creado
        result = df_tmp

        # guardar el dataframe en un archivo csv
        result.to_csv(f"..\\Script\\control_carga_cognos.csv",
                  sep="|", index=False)

 

def obtener_archivos(ruta):
    # Listar archivos de una carpeta especifica

    files = os.listdir(ruta)
    return files


def transferencia_cognos():
    # Transferencia SFTP a la nube de Varicent

    sftpHost = 'sftp.spm.varicent.com'
    sftpPort = 22
    userName = 'telefonicaperuprod'
    pwd = 'Varicent*12345'

    # Creación de conexión cifrada
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(hostname=sftpHost, port=sftpPort,
                username=userName, password=pwd)
    sftp_client = ssh.open_sftp()

    files = obtener_archivos('..\\Output')

    def transferir_archivo(file):
        sftp_client.put(f'../Output/{file}', f'Data/{file}')
        print(f"Se transfirió el archivo {file}")

    # # Envio de archivos csv a la carpeta Data en Produccion Varicent
    # for file in files:
    #     sftp_client.put(f'../Output/{file}', f'Data/{file}')
    #     print(f"Se transfirio el archivo {file}")

    # Uso de hilos para la transferencia concurrente
    
    archivos_excluidos = {"tsdPenalidadFija.csv", "ConsolidadoFija.csv", "maestrasegmentonegociosfija.csv", "SEGMENTO.csv"}

    # Fase 1: Ejecutar hilos para archivos de menor peso
    files_filtrados = [file for file in files if file not in archivos_excluidos]

    threads = []
    for file in files_filtrados:
        thread = threading.Thread(target=transferir_archivo, args=(file,))
        threads.append(thread)
        thread.start()

    # Espera a que todos los hilos terminen
    for thread in threads:
        thread.join()

    # Fase 2: Ejecutar hilos para archivos excluidos
    threads = []
    for file in archivos_excluidos:
        thread = threading.Thread(target=transferir_archivo, args=(file,))
        threads.append(thread)
        thread.start()

    # Espera a que todos los hilos terminen
    for thread in threads:
        thread.join()

    sftp_client.close()
    ssh.close()

def generar_fechaActual():

    # Obteniendo la fecha actual
    today = date.today()

    # Formateando la fecha resultante
    formatted_date = today.strftime('%d/%m/%Y')

    return formatted_date

def generar_PeriodoActual():

    # Obteniendo la fecha actual
    today = date.today()

    # Formateando la fecha resultante
    formatted_date = today.strftime('%Y%m')

    return formatted_date