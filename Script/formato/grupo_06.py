CoberturaNodosCobranza = {
    "structure_init": {
        "Cliente": str,
        "Cabecera": str,
        "IdCliente": str,
        "Id Fiscal": str,
        "SegmentoCliente": str,
        "Visitable": str,
        "CategoriaSF": str,
        "Nodo": str,
        "Propietario": str,
        "Sector Cliente": str,
        "Territorio": str,
        "Nivel_VP1": str,
        "Nivel_VP2": str,
        "Nivel_VP3": str,
        "PaisesNodo": str,
        "IdNodo": str,
        "Canal": str,
        "Entidad": str,
        "Ruc Entidad": str,
        "Matricula": str

    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\CoberturaNodosCobranza.xlsx",
    "structure_date": [
        "Hoy"
        ],

    "order_import" :[
        "Cliente",
        "Cabecera",
        "IdCliente",
        "Id Fiscal",
        "SegmentoCliente",
        "Visitable",
        "CategoriaSF",
        "Nodo",
        "Propietario",
        "Sector Cliente",
        "Territorio",
        "Nivel_VP1",
        "Nivel_VP2",
        "Nivel_VP3",
        "PaisesNodo",
        "IdNodo",
        "Canal",
        "Entidad",
        "Ruc Entidad",
        "Periodo",
        "Matricula",
        "Hoy"
    ]
}


CuotaBonoCaptura = {
    "structure_init": {
        "Canal" : str,
        "Entidad" : str,
        "RUC" : str,
        "MATRÍCULA" : str,
        "NODO CLIENTES" : str,
        "NODO NO CLIENTES" : str,
        "CUOTA PRE CÁLCULO" : str,
        "MESES DE ANTIGÜEDAD DE LA CARTERA" : str

    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\CuotaBonoCaptura.xlsx",
    "structure_date": [
        "MES PLANILLA COMERCIAL",
        "MES ENTREGA DE CARTERA"
        ],

    "order_import" :[
        "Canal",
        "Entidad",
        "RUC",
        "MATRÍCULA",
        "NODO CLIENTES",
        "NODO NO CLIENTES",
        "MES PLANILLA COMERCIAL",
        "MES ENTREGA DE CARTERA",
        "CUOTA PRE CÁLCULO",
        "MESES DE ANTIGÜEDAD DE LA CARTERA"
    ]
}




BonoGastoFijoCoberturaACE = {
    "structure_init": {
        "idCanal" : str,
        "dsCanal" : str,
        "PayeeID" : str,
        "dsEntidad" : str,
        "nuGastoFijo" : str,
        "nuBonoPostventa" : str,
        "nuCobertura" : str,
        "dsCombo" : str

    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoCoberturaACE.xlsx",
    "structure_date": [
        "fePeriodo"
        ],

    "order_import" :[
        "fePeriodo",
        "idCanal",
        "dsCanal",
        "PayeeID",
        "dsEntidad",
        "nuGastoFijo",
        "nuBonoPostventa",
        "nuCobertura",
        "dsCombo"

    ]
}


PenalBaja_x_Alta_B2B_FSFija = {
    "hash": {
        "encode": True,
        "structure_hash": [
            "dsPeriodoCarga",
            "idOrdenOrigen",
            "idOrdenDestino",
            "IdTipoPenalidad",
            "idCanalComisionUsu",
            "PayeeId"]
    },
    "structure_init": {
        "dsPeriodoCarga" : str,
        "idOrdenOrigen" : str,
        "idOrdenDestino" : str,
        "idAccionOrden" : str,
        "idSuscriber" : str,
        "dsCodTipoOrden" : str,
        "IdTipoPenalidad" : str,
        "dsTipoPenalidad" : str,
        "DsProductoAlta" : str,
        "dsFamilia" : str,
        "dsEstado" : str,
        "idCanalComisionUsu" : str,
        "dsZonal" : str,
        "dsVendedor" : str,
        "dsPtoVentaId" : str,
        "dsSegVendedor" : str,
        "PayeeId" : str,
        "dsMsisdn" : str,
        "feTX" : str,
        "nuArpu" : str,
        "dsObservaciones" : str,
        "dsArchivo" : str

    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\PenalBaja_x_Alta_B2B_FSFija.xlsx",
    "structure_date": [
        "feCarga",
        "fec_alta",
        "feBajaTx"
        ]
    ,

    "new_fields": {
        "nuComision":"" ,
        "nuMontoPenalidad":"0"

    },
    "default_fields_0": [
        "idOrdenOrigen",
        "idOrdenDestino",
        "idAccionOrden",
        "idSuscriber",
        "dsCodTipoOrden",

        "dsVendedor",
        "dsPtoVentaId",
        "dsSegVendedor",
        "PayeeId",
        "dsMsisdn",
        "nuArpu"
        ]
    ,
    "default_fields_blank": [
        "dsObservaciones"
    ],
    "structure_final": {
        "fec_alta":"feAlta"
    },
    "order_import" :[
        "idHash",
        "feCarga",
        "dsPeriodoCarga",
        "idOrdenOrigen",
        "idOrdenDestino",
        "idAccionOrden",
        "idSuscriber",
        "dsCodTipoOrden",
        "IdTipoPenalidad",
        "dsTipoPenalidad",
        "DsProductoAlta",
        "dsFamilia",
        "dsEstado",
        "idCanalComisionUsu",
        "dsZonal",
        "dsVendedor",
        "dsPtoVentaId",
        "dsSegVendedor",
        "PayeeId",
        "dsMsisdn",
        "feTX",
        "feAlta",
        "feBajaTx",
        "nuDiasFeAltaFeBaja",
        "nuArpu",
        "nuComision",
        "dsObservaciones",
        "dsArchivo",
        "nuMontoPenalidad",
        "idCanalComisionUsuAmd"

    ]
}