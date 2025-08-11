
from modules.librerias import *

def generar_hash(df, tmp_dictionary):

    if "hash" in tmp_dictionary:
        df["idHash"] = ''

        for col in tmp_dictionary["hash"]["structure_hash"]:
            
            # Rellenando campos vacios
            if df[col].isnull().any():
                df[col] = df[col].fillna('')
                                                              
            df["idHash"] = df["idHash"] + df[col].astype(str)

        if tmp_dictionary["hash"]["encode"]:
            # df["idHash"] = df["idHash"].apply(lambda x: hashlib.md5(
            #     x.encode()).hexdigest()).apply(str.upper)
            df["idHash"] = df["idHash"].apply(lambda x: hashlib.sha256(x.encode()).hexdigest()).apply(str.upper)

    return df



def generar_fechaProceso():

    # # Obteniendo la fecha actual
    # today = date.today()

    # # Obteniendo la fecha del día 15 del mes anterior
    # last_month = today.replace(day=15) - timedelta(days=30)
    # last_month = today.replace(day=15)

    # # Formateando la fecha resultante
    # formatted_date = last_month.strftime('%d/%m/%Y')
    
    today = date.today()
    
    # Obteniendo la fecha del último día del mes anterior
    first_day_of_current_month = today.replace(day=1)
    last_day_of_previous_month = first_day_of_current_month - timedelta(days=1)

    # Formateando la fecha resultante
    formatted_date = last_day_of_previous_month.strftime('%d/%m/%Y')

    return formatted_date

def generar_fechaActual():

    # Obteniendo la fecha actual
    today = date.today()

    # Formateando la fecha resultante
    formatted_date = today.strftime('%d/%m/%Y')

    return formatted_date

def generate_new_fields(df, tmp_dictionary):
    if tmp_dictionary["new_fields"] is not None:
        for col, value in tmp_dictionary["new_fields"].items():
            df[col] = value

    return df

def generar_fields_na(df, tmp_dictionary):

    if tmp_dictionary["default_fields_na"] is not None:
        df[tmp_dictionary["default_fields_na"]] = df[tmp_dictionary["default_fields_na"]].fillna("N/A")

    return df

def generar_fields_blank(df, tmp_dictionary):

    if tmp_dictionary["default_fields_blank"] is not None:
        df[tmp_dictionary["default_fields_blank"]] = df[tmp_dictionary["default_fields_blank"]].fillna("")

    return df

def generar_fields_0(df, tmp_dictionary):

    if tmp_dictionary["default_fields_0"] is not None:
        df[tmp_dictionary["default_fields_0"]] = df[tmp_dictionary["default_fields_0"]].fillna("0")

    return df

def generate_duplicated_fields(df, tmp_dictionary):
    if "new_duplicates" in tmp_dictionary:
        for col, value in tmp_dictionary["new_duplicates"].items():
            df[value] = df[col]

    return df

def limpiar_cadena_texto(df):

    # Eliminando espacios al inicio y fin de cadenas
    # df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
    df = df.apply(lambda col: col.str.strip() if col.dtype == 'object' else col)

    # Eliminando las tildes de las cadenas de texto
    # df = df.applymap(lambda x: unidecode(x) if isinstance(x, str) else x)
    df = df.apply(lambda col: col.apply(lambda x: unidecode(x) if isinstance(x, str) else x) if col.dtype == 'object' else col)

    # Poniendo en mayusculas las cadenas de texto
    # df = df.applymap(lambda x: x.upper() if isinstance(x, str) else x)
    df = df.apply(lambda col: col.str.upper() if col.dtype == 'object' else col)

    df = df.apply(lambda col: col.str.replace("\xa0", " ") if col.dtype == 'object' else col)

    return df

