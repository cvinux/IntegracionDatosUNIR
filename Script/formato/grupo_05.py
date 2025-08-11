BonoGastoFijoCoberturaPDV = {
    "structure_init": {
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "dsCodPDV":str,
        "dsDescPDV":str,
        "nuGastoFijo":str,
        "nuBonoPostventa":str,
        "nuCobertura":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoCoberturaPDV.xlsx",
    "structure_date": [
        "fePeriodo"
        ]
}

BonoGastoFijoEfectividadAltas = {
    "structure_init": {
        "dsNegocio":str,
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "dsCombo":str,
        "nuPeso":str,
        "nuVddminimos":str,
        "dsTipoObjetivo":str,
        "nuObjetivoProductividad":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoEfectividadAltas.xlsx",
    "structure_date": [
        "fePeriodo"
        ]
}


BonoGastoFijoPDV = {
    "structure_init": {
        "dsNegocio":str,
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "DNI_Vendedor":str,
        "dsCombo":str,
        "nuPeso":str,
        "dsTipoObjetivo":str,
        "nuObjetivo":str,
        "dsCodPDV":str,
        "dsDescPDV":str,
        "Nombre_Vendedor":str
        
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoPDV.xlsx",
    "structure_date": [
        "fePeriodo",
        "Fecha_Alta"
        ],
    "structure_final": {
        "PUNTO_VENTA":"dsDescPDV",
        "JVPVC_VCOD_PTO_VTA":"dsCodPDV"
    },
    "order_import" :[
        "dsNegocio",
        "fePeriodo",
        "idCanal",
        "dsCanal",
        "PayeeID",
        "dsEntidad",
        "dsCodPDV",
        "dsDescPDV",
        "DNI_Vendedor",
        "Nombre_Vendedor",
        "Fecha_Alta",
        "dsCombo",
        "nuPeso",
        "dsTipoObjetivo",
        "nuObjetivo"
    ]
}


SIAM = {
    "structure_init": {
        "JVVEC_VNRO_DOCUMENTO":str,
        "PUNTO_VENTA":str,
        "JVPVC_VCOD_PTO_VTA":str,
        "JVVEC_VPRI_NOMBRE":str,
        "JVVEC_VAPELLIDO_PATERNO":str,
        "JVVEC_VAPELLIDO_MATERNO":str
    },
    "file_path": f"..\\..\\Fuentes\\Jerarquia_Ventas\\SIAM.xlsx",
    "structure_date": [
        "FECHA_MODIFICACION_STD",
        "FECHA_ALTA_STD"
        ]
}


RetiroPenalCorrectiva_FSFija = {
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
        "dsPeriodoCarga":str,
        "idOrdenOrigen":str,
        "idOrdenDestino":str,
        "idAccionOrden":str,
        "idSuscriber":str,
        "dsCodTipoOrden":str,
        "IdTipoPenalidad":str,
        "dsTipoPenalidad":str,
        "DsProductoAlta":str,
        "dsFamilia":str,
        "dsEstado":str,
        "idCanalComisionUsu":str,
        "dsZonal":str,
        "dsVendedor":str,
        "dsPtoVentaId":str,
        "dsSegVendedor":str,
        "PayeeId":str,
        "dsMsisdn":str,
        "nuArpu":str,
        "dsObservaciones":str,
        "dsArchivo":str,
        "idCanalComisionUsu":str

    },
    "file_path": f"..\\..\\Fuentes\\Prevencion_Fraude\\RetiroPenalCorrectiva_FSFija.xlsx",
    "structure_date": [
        "feCarga",
        "feTX",
        "fec_alta",
        "feBajaTx"
        ],

    "new_fields": {
        "nuComision":"0",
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
        ],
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