
Financiamiento_Payjoy = {
   
    "structure_init": {
        "Periodo" : str,
        "ORDER_KEY" : str,
    
        "DESC_EQUIPO" : str,
        "CUSTOMER_KEY" : str,
        "SUBSCRIBER_KEY" : str,
        "CLIENTE" : str,
        "AGENT_DESC" : str,
        "EMPLOYEE_KEY" : str,
        "STORE_KEY" : str,
        "TELEFONO" : str,
        "IMEI_ACTUAL" : str,
        "TIPO_DOC" : str,
        "NRO_DOC" : str,
        "COD_PLAN" : str,
        "DESC_PLAN" : str,
        "CARGO_FIJO" : str,
        "PRECIO" : str,
        "COSTO_EQUIPO" : str,
        "canal_web" : str,
        "Desc_financiamiento" : str,
        "TIPO_VENTA" : str


    },
    "file_path": f"..\\..\\Fuentes\\Aseguramiento_Ingresos\\Financiamiento_Payjoy.xlsx",
    "structure_date": [
            "ORDER_ACTION_START_DATE"
        ]
    ,
    "structure_final": {
        "DESC_EQUIPO":"terminal",
        "TIPO_VENTA" : "TIPO DE VENTA"
    },
    "order_import" :[
        "Periodo" ,
        "ORDER_KEY" ,
        "ORDER_ACTION_START_DATE" ,
        "terminal",
        "CUSTOMER_KEY",
        "SUBSCRIBER_KEY",
        "CLIENTE",
        "AGENT_DESC",
        "EMPLOYEE_KEY",
        "STORE_KEY",
        "TELEFONO",
        "IMEI_ACTUAL",
        "TIPO_DOC",
        "NRO_DOC",
        "COD_PLAN",
        "DESC_PLAN",
        "CARGO_FIJO",
        "PRECIO",
        "COSTO_EQUIPO",
        "canal_web",
        "Desc_financiamiento",
        "TIPO DE VENTA"
    ]
}

Ventas_iphone15 = {
   
    "structure_init": {
        "ORDER_KEY" : str,
        "TELEFONO" : str,
        "terminal" : str,
        "canal_web" : str

    },
    "file_path": f"..\\..\\Fuentes\\Aseguramiento_Ingresos\\Ventas_iphone15.xlsx",
    "structure_date": [
   
        ]
    ,

    "new_fields": {
        "MARCA":"APPLE" ,
        "idTerminal":"1"

    },
    "structure_final": {
        "terminal":"TERMINAL",
        "canal_web":"CANAL"
    },
    "order_import" :[
        "ORDER_KEY",
        "TELEFONO",
        "MARCA",
        "TERMINAL",
        "idTerminal",
        "CANAL"
    ]
}


CIERRE_BLINDAJE = {
   
    "structure_init" : {
        "ID_CLIENTE" : str,
        "RUC" : str,
        "RAZON_SOCIAL" : str,
        "TELEFONO" : str,
        "PLAN" : str,
        "CICLO" : str,
        "DESCUENTO" : str,
        "PERIODO DEL DESCUENTO" : str,
        "CASO" : str,
        "OBSERVACIONES" : str,
        "RESULTADO" : str,
        "IDCANAL" : str,
        "AGENCIA" : str,
        "AGENCIA_PAYEEID" : str,
        "PRODUCTO" : str,
        "ESTADO_LINEA" : str,
        "ESTADO_FINAL" : str,
        "SUB_ESTADO_FINAL" : str,
        "GAP" : str,
        "FLAG_BLINDAJE" : str,
        "CF_INICIAL" : str,
        "CF_FINAL" : str



    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\CIERRE_BLINDAJE.xlsx",
    "structure_date": [
            "FECHA INGRESO SF" 
        ]
    ,
   
    "order_import" :[
        "ID_CLIENTE",
        "RUC",
        "RAZON_SOCIAL",
        "TELEFONO",
        "PLAN",
        "CICLO",
        "DESCUENTO",
        "PERIODO DEL DESCUENTO",
        "CASO",
        "FECHA INGRESO SF",
        "OBSERVACIONES",
        "RESULTADO",
        "IDCANAL",
        "AGENCIA",
        "AGENCIA_PAYEEID",
        "ESTADO_LINEA",
        "PRODUCTO",
        "ESTADO_FINAL",
        "SUB_ESTADO_FINAL",
        "GAP",
        "FLAG_BLINDAJE",
        "CF_INICIAL",
        "CF_FINAL"

    ]
}


AuxBlindaje = {
   
    "structure_init": {
        "RUC" :str,
        "RAZON_SOCIAL":str,
        "PERIODO":str

    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\BBDD_BLINDAJE.xlsx",
    "structure_date": [

        ]
    ,
    
    "new_fields": {
        "idCanal":"GN" 

    },
    "structure_final": {
        "RUC" : "dsRucCliente",
        "RAZON_SOCIAL" : "dsNumCliente",
        "PERIODO" : "Periodo"

    },
    "order_import" :[
        "idCanal",
        "dsRucCliente",
        "dsNumCliente",
        "Periodo"


    ]
}



BAM_B2B = {
   
    "structure_init": {
        "periodo" : str,
        "codigo_canal" : str,
        "order_key" : str,
        "ruc_cliente" : str,
        "suscriber" : str,
        "telefono" : str,
        "product_desc" : str


    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\BAMS_B2B.xlsx",
    "structure_date": [

        ]
    ,
    "order_import" :[
        "periodo",
        "codigo_canal",
        "order_key",
        "ruc_cliente",
        "suscriber",
        "telefono",
        "product_desc"

    ]
}

FuenteTopeBonoBlindaje = {
   
    "structure_init": {
        "periodo" : str,
        "codcanal" : str,
        "canal" : str,
        "ruc" : str,
        "desentidad" : str,
        "Q_Cazadores" : str,
        "Tope_Unitario_por_cazador" : str


    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\FuenteTopeBonoBlindaje.xlsx",
    "structure_date": [

        ]
    ,
    "order_import" :[
        "periodo" ,
        "codcanal",
        "canal" ,
        "ruc" ,
        "desentidad" ,
        "Q_Cazadores" ,
        "Tope_Unitario_por_cazador" 

    ]
}

