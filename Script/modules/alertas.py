

from modules.librerias import *
from modules.agrupacion import *

def validar_archivo(tmp_dictionary, extension , delimiter,sheet_name = None ):

    #Definiendo bandera para determinar si el archivo es correcto
    flag = False

    # Lista para almacenar errores
    errores = []

    #Extrayendo las columnas de la estructura del formato
    cols = list(tmp_dictionary["structure_init"].keys())
    
    cols = cols + tmp_dictionary["structure_date"]

    # Obteniendo la fecha actual
    today = date.today()

    fecha_ejecucion = today.strftime('%d/%m/%Y')
    
    fuente = tmp_dictionary["file_path"].split("\\")[-1]
    ruta = tmp_dictionary["file_path"].split("\\")[-2]
    #Transformando el flag si existe o no el archivo
    
    try:
        if extension == "xlsx":
            if sheet_name is None:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"])
            else:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"],sheet_name = sheet_name)
        else:
            df = pd.read_csv(tmp_dictionary["file_path"],sep=delimiter, usecols=cols, dtype=tmp_dictionary["structure_init"],
                        parse_dates=tmp_dictionary["structure_date"],dayfirst=True, engine='python')
        
        flag = True
    

    except KeyError as e:
        error_type = "Columna no encontrada"
        error_column = "Verifica los nombres de las columnas especificadas."
        error_description = f"{e}."
        errores.append([fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column])
        
        notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column)
        sleep(2)
    
    except ValueError as e:
        error_type = "Columna no encontrada"
        error_column = "Verifica los nombres de las columnas especificada."
        error_description = f"{e}."
        errores.append([fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column])
        
        notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column)
        sleep(2)
    
    except FileNotFoundError as e:
        error_type = "Archivo no encontrado"
        error_column = "Verifica que el archivo existe en la ruta especificada."
        error_description = f"{e}."
        errores.append([fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column])
       
        notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column)
        sleep(2)
    
    except PermissionError as e:
        error_type = "Permiso denegado"
        error_column = "Verifica los permisos del archivo y del directorio."
        error_description = f"{e}."
        errores.append([fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column])

        notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column)
        sleep(2)
    
    except TypeError as e:
        error_type = "Tipo de dato incorrecto"
        error_column = "Revisa los tipos de datos en los parámetros proporcionados."
        error_description = f"{e}. "
        errores.append([fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column])

        notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column)
        sleep(2)


    for error in errores:
        crear_control_errores(*error)

    return flag


def validar_error_archivo_no_encontrado(tmp_dictionary, extension , delimiter , sheet_name= None):

    items_error = []

    #Extrayendo las columnas de la estructura del formato
    cols = list(tmp_dictionary["structure_init"].keys())
    
    cols = cols + tmp_dictionary["structure_date"]

    #Transformando el flag si existe o no el archivo
    
    try:
        if extension == "xlsx":
            if sheet_name is None:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"])
            else:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"],sheet_name = sheet_name)
        else:
            df = pd.read_csv(tmp_dictionary["file_path"],sep=delimiter, usecols=cols, dtype=tmp_dictionary["structure_init"],
                        parse_dates=tmp_dictionary["structure_date"],dayfirst=True, engine='python')
    
    except KeyError as e:
        items_error.append(False)
        items_error.append(e)
        return items_error
    
    except ValueError as e:
        items_error.append(False)
        items_error.append(e)
        return items_error
    
    except FileNotFoundError as e:
        items_error.append(True)
        items_error.append(e)
        return items_error

    except PermissionError as e:
        items_error.append(False)
        items_error.append(e)
        return items_error
    
    except TypeError as e:
        items_error.append(False)
        items_error.append(e)
        return items_error 



def notificar_error_usuario(fecha_ejecucion,ruta,fuente,  error_type, error_description, error_column):

     # Leer archivo de control
    df_owners = pd.read_excel(f"..\\Script\\matriz_owner_fuentes.xlsx")

    # Filtrar el DataFrame
    correo_responsable = df_owners[(df_owners['CARPETA'] == ruta) & (df_owners['ARCHIVO'] == fuente)]['RESPONSABLE_FUENTE'].tolist()

    # Filtrar el DataFrame
    correo_encargado = df_owners[(df_owners['CARPETA'] == ruta) & (df_owners['ARCHIVO'] == fuente)]['RESPONSABLE_FORMATO'].tolist()

    # Enviar correo
    config = configparser.ConfigParser()
    config.read("config.init")

    if "SETTINGS" in config:
        settings = config["SETTINGS"]
    else:
        settings = {}

    # Extrayendo parametros para formatear el correo
    API = settings.get("APIKEY", None)
    from_email = settings.get("FROM", None)
    to_emails = settings.get("TO", None)
    to_emails = correo_responsable + correo_encargado + [to_emails]
    subject = "[PER] Alerta en archivo"

    html_content = f'''
    <html>
        <head></head>
        <body>
            <p> Se adjunta el detalle del error al procesar la validacion del archivo {fuente}</p>
            <p><b>Tipo de error:</b> {error_type} </p>
            <p><b>Columnas afectadas:</b> {error_column} </p>
            <p><b>Descripcion:</b> {error_description} </p>
            <p><i>(Ejecucion del proceso {fecha_ejecucion})</i> </p>
            
        </body>
    </html>
    '''

    # Creando Conexion segura
    ssl._create_default_https_context = ssl._create_unverified_context
    

    send_email(API, from_email, to_emails, subject, html_content)


def crear_control_errores(Fecha, ruta, fuente, Tipo_Error, Descripción, Observacion):


    # crear un dataframe con los datos solicitados
    df_tmp = pd.DataFrame({'Fecha': [Fecha], 'Ruta': [ruta],
                           'Fuente': [fuente], 'Categoria': [Tipo_Error], 
                           'Descripcion': [Descripción], 'Observacion': [Observacion]}, dtype=str)

    # print(df_tmp)

    try:
        # Leer archivo de control
        existente = pd.read_csv(f"..\\Script\\control_errores.csv", dtype= {"Fecha":str, "Ruta":str, "Fuente":str,
                                                                             "Categoria":str,"Descripcion":str,
                                                                            "Observacion":str},sep="|")
        # combinar los dataframes y eliminar cualquier registro duplicado

        # Concatenando df
        result = pd.concat([existente, df_tmp], axis=0)

        
        # Actualizar el archivo de control
        result.to_csv(f"..\\Script\\control_errores.csv",
                    sep="|", index=False)
        
    except FileNotFoundError:
        # si el archivo no existe, simplemente guardar el dataframe creado
        result = df_tmp

        # guardar el dataframe en un archivo csv
        result.to_csv(f"..\\Script\\control_errores.csv",
                  sep="|", index=False)


def generar_fechaActual():

    # Obteniendo la fecha actual
    today = date.today()

    # Formateando la fecha resultante
    formatted_date = today.strftime('%d/%m/%Y')

    return formatted_date


def send_email(API, from_email, to_emails, subject, html_content):
    if API != None and from_email != None and len(to_emails) > 0:
        message = Mail(from_email, to_emails, subject, html_content= html_content)

        try:
            sg = SendGridAPIClient(API)
            response = sg.send(message)
            # print(response.status_code)
            # print(response.body)
            # print(response.headers)
            print("Se envio alerta por correo")
        except Exception as e:
            # print(e.message)
            print("No se envio alerta por correo")


def validar_fuente(import_consolidado, fuente, checklist, extension = "xlsx", delimiter ="|", sheet_name=None):


    if not validar_archivo(fuente, extension, delimiter, sheet_name):
        items_err = validar_error_archivo_no_encontrado(fuente, extension, delimiter, sheet_name)

        # if validar_error_archivo_no_encontrado(fuente, extension, delimiter):
        if items_err[0]:
            
            checklist.append([import_consolidado, fuente["file_path"].split("\\")[-2],fuente["file_path"].split("\\")[-1],"🕐", "Archivo no cargado"])
        else:
            checklist.append([import_consolidado, fuente["file_path"].split("\\")[-2],fuente["file_path"].split("\\")[-1],"❌", items_err[1]])
    else:
        # Validacion de fondo

        checklist.append([import_consolidado, fuente["file_path"].split("\\")[-2],fuente["file_path"].split("\\")[-1],"✅","Archivo validado correctamente"])

    return checklist

def crear_control_status(df_tmp):

    try:
        # Leer archivo de control
        existente = pd.read_csv(f"..\\Script\\status.csv", dtype= {"FECHA":str, "IMPORT":str, "RUTA":str,
                                                                             "FUENTE":str,"ESTADO":str},sep="|")
        # combinar los dataframes y eliminar cualquier registro duplicado

        # Concatenando df
        result = pd.concat([existente, df_tmp], axis=0)
        result = result.drop_duplicates(subset=['FECHA', 'IMPORT','RUTA','FUENTE'], keep='last')
        
        # Actualizar el archivo de control
        result.to_csv(f"..\\Script\\status_fuentes.csv",
                    sep="|", index=False, encoding='utf-8')
        
    except FileNotFoundError:
        # si el archivo no existe, simplemente guardar el dataframe creado
        result = df_tmp

        # guardar el dataframe en un archivo csv
        result.to_csv(f"..\\Script\\status_fuentes.csv",
                  sep="|", index=False, encoding='utf-8')
        


from modules.librerias import *


def validar_estructura_archivo(tmp_dictionary, extension = "xlsx", delimiter ="|", sheet_name=None):

    #Definiendo bandera para determinar si el archivo es correcto
    flag = False

    #Extrayendo las columnas de la estructura del formato
    cols = list(tmp_dictionary["structure_init"].keys())
    
    cols = cols + tmp_dictionary["structure_date"]

    #Transformando el flag si existe o no el archivo
    
    try:
        if extension == "xlsx":
            if sheet_name is None:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"])
            else:
                df = pd.read_excel(tmp_dictionary["file_path"], usecols=cols, dtype=tmp_dictionary["structure_init"],
                            parse_dates=tmp_dictionary["structure_date"],sheet_name = sheet_name)
        else:
            df = pd.read_csv(tmp_dictionary["file_path"],sep=delimiter, usecols=cols, dtype=tmp_dictionary["structure_init"],
                        parse_dates=tmp_dictionary["structure_date"],dayfirst=True, engine='python')
        
        flag = True
            
    except Exception as e:
        error_type = "Columna no encontrada"
        error_description = f"Error: {e}"
        # print(error_type, error_description)

    return flag




def crear_estructura_tabla_validacion(checklist):

    # Creando matriz de correo status
    df_checklist = pd.DataFrame(checklist, columns=['IMPORT','RUTA', 'FUENTE', 'ESTADO', 'DETALLE'])
    
    df_tmp = df_checklist.copy()
    
    # Agregar una columna de número de fila (empezando desde 1)

    df_checklist.insert(0, 'N°', range(1, len(df_checklist) + 1))

    # Convertir el DataFrame a HTML
    html_table = df_checklist.to_html(index=False, justify='center')

    # Enviar correo
    config = configparser.ConfigParser()
    config.read("config.init")

    if "SETTINGS" in config:
        settings = config["SETTINGS"]
    else:
        settings = {}

    # Extrayendo parametros para formatear el correo
    API = settings.get("APIKEY", None)
    from_email = settings.get("FROM", None)
    to_emails = settings.get("TO", None)
    to_emails = ["edison.valdez@telefonica.com"] + [to_emails]
    subject = "[PER] Status: Estructura de Fuentes Automatizadas"

   # to_emails = ["oscarm.navarro@telefonica.com","katty.montenegro@telefonica.com","giomar.paucar@telefonica.com","angel.oshita@telefonica.com","aaron.calderon@telefonica.com","judith.inga@telefonica.com","jose.vasquezh@telefonica.com","luis.gallarday@telefonica.com","edison.valdez@telefonica.com"] + [to_emails]
   #subject = "[PER] Status: Estructura de Fuentes Automatizadas"

    html_content = f'''
    <html>
        <head></head>
        <body>
            <p>Se adjunta la tabla de estatus de fuentes que se procesan por Python:</p>
            <p><i>(Validacion de formatos/estructuras)</i></p>
            <p><b>Leyenda:</b> ✅Fuente lista 🕐Fuente pendiente ❌ Fuente con error</p>
            {html_table}
        </body>
    </html>
    '''

    # Creando Conexion segura
    ssl._create_default_https_context = ssl._create_unverified_context
    
    send_email(API, from_email, to_emails, subject, html_content)

    # Generando metadata para reporteria de status
    df_tmp["FECHA"] = generar_fechaActual()

    mapeo_segmento = {
                "❌": "0",
                "✅": "1",
                "🕐":"2"
            }

     
    df_tmp = df_tmp.assign(ESTADO=df_tmp['ESTADO'].map(mapeo_segmento).fillna(""))
    
    df_tmp = df_tmp.drop(columns=['DETALLE'])

    return df_tmp