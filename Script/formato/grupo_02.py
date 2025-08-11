
Cartera_Caeq = {
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\Cartera_Caeq.txt",
    "structure_init": {
        "RUC": str,
        "RAZON_SOCIAL": str,
        "COD ENTIDAD": str,
        "AGENCIA": str,
        "SUB_SEGMENTO": str,
        "RUC_ENTIDAD": str,
        "CANAL": str,
        "PERIODO": str,
        "REGION": str,
        "idhash": str,
        "dsperiodocarga": str
    },
    "structure_date": ["fecarga"],
    "structure_final": {
        "RUC": "dsRuc",
        "RAZON_SOCIAL": "dsRazonSocial",
        "COD ENTIDAD": "dsCodEntidad",
        "AGENCIA": "dsEntidad",
        "SUB_SEGMENTO": "dsSubSegmento",
        "RUC_ENTIDAD": "dsRucEntidad",
        "CANAL": "dsCodCanal",
        "PERIODO": "dsPeriodo",
        "REGION": "dsNodoCanal",
        "idhash": "idHash",
        "fecarga": "feCarga",
        "dsperiodocarga": "dsPeriodoCarga"
    },
    "new_fields": {
        "concepto": "CARTERA"
    },
    "order_import": [
            "dsRuc",
            "dsRazonSocial",
            "dsCodEntidad",
            "dsEntidad",
            "dsSubSegmento",
            "dsRucEntidad",
            "dsCodCanal",
            "dsPeriodo",
            "dsNodoCanal",
            "idHash",
            "feCarga",
            "dsPeriodoCarga",
            "concepto"
    ],
    "default_fields_na": ["dsRazonSocial", "dsEntidad", "dsSubSegmento", "dsCodCanal", "dsNodoCanal"],
    "default_fields_0": ["dsRuc", "dsCodEntidad", "dsRucEntidad"],
    "hash": {
        "encode": True,
        "structure_hash": ["dsRuc", "dsCodCanal", "dsPeriodo"]
    }
}


maestrasegmentonegociosfija = {
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\seg_neg.txt",
    "structure_init": {
        "RUC": str,
        "RAZON_SOCIAL": str,
        "SEGMENTO": str,
        "SUB_SEGMENTO": str, # ANTES ALTO_VALOR_PREMIUN
        # "OBSERVACION": str,
        "PERIODO": str,
        "ENTIDAD" : str,
        "RUC_ENTIDAD": str,
        "MATRICULA": str
    },
    "structure_final": {
        "RUC": "dsRuc",
        "RAZON_SOCIAL": "dsRazonSocial",
        "SEGMENTO": "dsSegmento",
        "SUB_SEGMENTO": "dsSubSegmento",
        # "OBSERVACION": "dsObservacion",
        "PERIODO": "dsPeriodo",
        "ENTIDAD" : "dsEntidad",
        "RUC_ENTIDAD": "dsRucEntidad",
        "MATRICULA": "dsMatricula"
    },
    "order_import":[
        "dsRuc",
        "dsRazonSocial",
        "dsSegmento",
        "dsSubSegmento",
        # "dsObservacion",
        "dsPeriodo",
        "dsDentroSegmento",
        "dsEntidad",
        "dsRucEntidad",
        "dsMatricula"
    ],
    "structure_date": [],
    "new_fields": {
        "dsDentroSegmento": "2"
    },
    "default_fields_na": ["dsRazonSocial", "dsSegmento", "dsSubSegmento"]

}


SEGMENTO = {
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\SEGMENTO.txt",
    "structure_init": {
        "RUC": str,
        "RAZON_SOCIAL": str,
        "SEGMENTO": str,
        "SUB_SEGMENTO": str,
        # "CODIGO CANAL": str,
        # "OBSERVACION": str,
        "PERIODO": str,
        "ENTIDAD" : str,
        "RUC_ENTIDAD" : str,
        "MATRICULA" : str

    },
    "structure_final": {
        "RUC": "dsRuc",
        "RAZON_SOCIAL": "dsRazonSocial",
        "SEGMENTO": "dsSegmento",
        "SUB_SEGMENTO": "dsSubSegmento",
        # "CODIGO CANAL": "dsCodEntidad",
        # "OBSERVACION": "dsObservacion",
        "PERIODO": "dsPeriodo",
        "ENTIDAD" : "dsEntidad",
        "RUC_ENTIDAD" : "dsRucEntidad",
        "MATRICULA" : "dsMatricula"
    },
    "order_import" : [
        "dsRuc",
        "dsRazonSocial",
        # "dsCodEntidad",
        "dsSegmento",
        "dsSubSegmento",
        # "dsObservacion",
        "dsPeriodo",
        "dsEntidad",
        "dsRucEntidad",
        "dsMatricula"

    ],
    "structure_date": [],
    "default_fields_na": ["dsRazonSocial", "dsSegmento", "dsSubSegmento"]

}

############
PagoDiferidoMovil = {
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\PagoDiferidoMovil.csv",
    "structure_init": {
        "dsPeriodoCarga": str,
        "idProducto": str,
        "dsFamiliaProducto": str,
        "idCanal": str,
        "dsCanal":str,
        "PayeeId": str,
        "dsTelefono": str,
        "idEstadoPlanta": str,
        "dsFuente": str,
        "nuCargoFijo": str,
        "nuGAP": str,
        "idNegocio": str,
        "idOrden": str,
        "idOrdenAction": str,
        "idSuscriber": str
    },
    "structure_date": ["feCarga", "feAlta"],

    "new_fields": {
        "idHash": "",
        "dsPeticion": ""
    },
    "default_fields_na": ["idProducto", "idCanal"],
    "default_fields_0": ["PayeeId", "dsTelefono"],
    "order_import":[
        "feCarga",
        "dsPeriodoCarga",
        "dsPeticion",
        "idProducto",
        "dsFamiliaProducto",
        "idCanal",
        "dsCanal",
        "PayeeId",
        "dsTelefono",
        "feAlta",
        "idEstadoPlanta",
        "dsFuente",
        "nuCargoFijo",
        "nuGAP",
        "idNegocio",
        "idOrden",
        "idOrdenAction",
        "idSuscriber",
        "idHash"
    ]

}


PagoDiferidoFija = {
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\PagoDiferidoFija.csv",
    "structure_init": {
        "dsPeriodoCarga": str,
        "dsPeticion": str,
        "idProducto": str,
        "dsFamiliaProducto": str,
        "idCanal": str,
        "dsCanal":str,
        "PayeeId": str,
        "dsTelefono": str,
        "idEstadoPlanta": str,
        "dsFuente": str,
        "nuCargoFijo": str,
        "nuGAP": str,
        "idNegocio": str
    },
    "structure_date": ["feCarga", "feAlta"],
    "new_fields": {
        "idHash": "",
        "idOrdenAction": "",
        "idSuscriber": "",
    },
    "default_fields_na": ["idProducto", "idCanal"],
    "default_fields_0": ["PayeeId", "dsTelefono"],
    "order_import":[
        "feCarga",
        "dsPeriodoCarga",
        "dsPeticion",
        "idProducto",
        "dsFamiliaProducto",
        "idCanal",
        "dsCanal",
        "PayeeId",
        "dsTelefono",
        "feAlta",
        "idEstadoPlanta",
        "dsFuente",
        "nuCargoFijo",
        "nuGAP",
        "idNegocio",
        "idOrden",
        "idOrdenAction",
        "idSuscriber",
        "idHash"
    ]

}