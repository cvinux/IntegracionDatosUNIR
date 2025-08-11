############################################
Penalidad_FijaFS = {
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
    "order_import" : ["idHash",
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
                      "idCanalComisionUsuAmd"]
}

PenalMigraDown_FSFija = {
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
        "sub_dsFamilia":str,
        "dsEstado":str,
        "idCanalComisionUsu":str,
        "dsZonal":str,
        "dsVendedor":str,
        "dsPtoVentaId":str,
        "dsSegVendedor":str,
        "PayeeId":str,
        "dsMsisdn":str,
        "nuArpu":str,
        "nuComision":str,
        "dsObservaciones":str,
        "dsArchivo":str,
        "nuMontoPenalidad":str
    },
    "file_path": f"..\\..\\Fuentes\\BI\\PenalMigraDown_FSFija.xlsx",
    "structure_date": [
        "feCarga",
        "feTX",
        "fec_alta",
        "feBajaTx"
        ],  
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
        "dsMsisdn"
        ],
    "new_fields":{
        "nuComision":"0",
        "nuMontoPenalidad":"0"
    },
    "structure_final": {
        "fec_alta": "feAlta",
        "sub_dsFamilia":"dsFamilia"

    }
}


PenalFraud_FSFija = {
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
        "nuComision":str,
        "dsObservaciones":str,
        "dsArchivo":str,
        "nuMontoPenalidad":str
    },
    "file_path": f"..\\..\\Fuentes\\Prevencion_Fraude\\PenalFraud_FSFija.xlsx",
    "structure_date": [
        "feCarga",
        "feTX",
        
        "feBajaTx"
        ],  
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
        "dsMsisdn"
        ],
    "new_fields":{
        "nuComision":"0",
        "nuMontoPenalidad":"0",
        "feAlta":"1/01/1900"
    }
}


PenalPreventiva_FSFija = {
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
        "nuComision":str,
        "dsObservaciones":str,
        "dsArchivo":str,
        "nuMontoPenalidad":str
    },
    "file_path": f"..\\..\\Fuentes\\Prevencion_Fraude\\PenalPreventiva_FSFija.xlsx",
    "structure_date": [
        "feCarga",
        "feTX",
        
        "feBajaTx"
        ],  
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
        "dsMsisdn"
        ],
    "new_fields":{
        "nuComision":"0",
        "nuMontoPenalidad":"0",
        "feAlta":"1/01/1900"
    }
}

############################################
BonoGastoFijoCobertura = {
    "structure_init": {
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "nuGastoFijo":str,
        "nuBonoPostventa":str,
        "nuCobertura":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoCobertura.xlsx",
    "structure_date": [
        "fePeriodo"
        ],
    "new_fields":{
        "nuBonoPostventa":"0"
    }
}

############################################
BonoGastoFijoPesoB2C = {
    "structure_init": {
        "dsNegocio":str,
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "dsCombo":str,
        "nuPeso":str,
        "dsTipoObjetivo":str,
        "nuObjetivo":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoPeso.xlsx",
    "structure_date": [
        "fePeriodo"
        ]
}

BonoGastoFijoPesoB2B = {
    "structure_init": {
        "dsNegocio":str,
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "dsCombo":str,
        "nuPeso":str,
        "dsTipoObjetivo":str,
        "nuObjetivo":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\BonoGastoFijoPeso.xlsx",
    "structure_date": [
        "fePeriodo"
        ]
}
############################################
MaestraCuotaNegociosTSD = {
    "hash": {
        "encode": True,
        "structure_hash": [
            "periodo",
            "codcanal",
            "ruc",
            "tipodebono"]
    },
    "order_import" : [
        "periodo",
        "codcanal",
        "canal",
        "codentidad",
        "ruc",
        "desentidad",
        "tipodebono",
        "objetivo",
        "bonobaseporentidad",
        "objetivorecurrente",
        "objetivonorecurrente",
        "bonobaserecurrente",
        "bonobasenorecurrente",
        "periodocarga",
        "id",
        "negocio",
        "fechacarga",
        "feInicio",
        "feFin"
    ],
    "default_fields_0": [
        "objetivorecurrente",
        "objetivonorecurrente",
        "bonobaserecurrente",
        "bonobasenorecurrente"
        ],
}


BonoGestionneg = {
    "structure_init": {
        "periodo":str,
        "codcanal":str,
        "canal":str,
        "ruc":str,
        "desentidad":str,
        "tipobono":str,
        "objetivo":str,
        "bonobaseentidad":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\BonoGestionneg.xlsx",
    "structure_date": [
        ],
    "structure_final": {
        "tipobono":"tipodebono",
        "bonobaseentidad":"bonobaseporentidad"
    }
}

fijaingre = {
    "structure_init": {
        "PERIODO":str,
        "Canal_id":str,
        "CANAL":str,
        "RUC":str,
        "DES. ENTIDAD":str,
        "TIPO DE BONO":str,
        "OBJETIVO":str,
        " BONO BASE POR ENTIDAD ":str,
        " OBJETIVO RECURRENTE ":str,
        " OBJETIVO NO RECURRENTE ":str,
        " BONO BASE RECURRENTE ":str,
        " BONO BASE NO RECURRENTE ":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2B\\fijaingre.xlsx",
    "structure_date": [
        ],
    "structure_final": {
        "PERIODO":"periodo",
        "Canal_id":"codcanal",
        "CANAL":"canal",
        "RUC":"ruc",
        "DES. ENTIDAD":"desentidad",
        "TIPO DE BONO":"tipodebono",
        "OBJETIVO":"objetivo",
        " BONO BASE POR ENTIDAD ":"bonobaseporentidad",
        " OBJETIVO RECURRENTE ":"objetivorecurrente",
        " OBJETIVO NO RECURRENTE ":"objetivonorecurrente",
        " BONO BASE RECURRENTE ":"bonobaserecurrente",
        " BONO BASE NO RECURRENTE ":"bonobasenorecurrente"
    }
    
}
############################################
ObjetivosRetenciones_Movil = {
    "structure_init": {
        "idNegocio":str,
        "idCanal":str,
        "PayeeID":str,
        "idProducto":str,
        "nuPorcentajeEfectividad":str,
        "nuindPorcentajeDesempeño":str,
        "nuPorcentajeDesempeño":str,
        "nuPorcentajeCalidad":str
    },
    "file_path": f"..\\..\\Fuentes\\Retenciones\\ObjetivosRetenciones_Movil.xlsx",
    "structure_date": [
        "fePeriodo"
        ],
    "structure_final": {
        "PayeeID":"dsRucComisionista",
        "idProducto":"idProductoBono",
        "nuPorcentajeEfectividad":"nuCumpEfectividad",
        "nuPorcentajeDesempeño":"nuIndCumpDesempeño",
        "nuindPorcentajeDesempeño":"nuCumpDesempeño",
        "nuPorcentajeCalidad":"nuCumpCalidad"
    },
    "order_import" : [
        "idHash",
        "feCarga",
        "dsPeriodoCarga",
        "fePeriodo",
        "idNegocio",
        "idCanal",
        "dsRucComisionista",
        "idProductoBono",
        "nuCumpEfectividad",
        "nuIndCumpDesempeño",
        "nuCumpDesempeño",
        "nuIndCumpServicio",
        "nuCumpCalidad"
    ],
    "default_fields_0": [
        "nuIndCumpDesempeño",
        "nuCumpDesempeño",
        "nuCumpCalidad"
        ],
    "hash": {
        "encode": True,
        "structure_hash": [
            "feCarga",
            "idCanal",
            "dsRucComisionista",
            "idProductoBono"
            ]
    }
}
############################################
PorcentajeCalidadEntidad = {
    "structure_init": {
        "idCanal":str,
        "PayeeID":str,
        "dsTipoProducto":str,
        "idCombo":str,
        "idProducto":str,
        "nuPorcentajeCalidad":str,
        "NivelAtencion":str,
        "nuPorcentajeEficiencia":str,
        "nuRetencion":str,
        "nuRegistroBajas":str
    },
    "file_path": f"..\\..\\Fuentes\\Retenciones\\PorcentajeCalidadEntidad.xlsx",
    "structure_date": [
        "fePeriodo"
        ],
    "structure_final": {
        "NivelAtencion":"nuNivelAtencion",
        "nuPorcentajeEficiencia":"nuEficiencia"
    },
    "order_import" : [
        "fePeriodo",
        "idCanal",
        "PayeeID",
        "dsTipoProducto",
        "idCombo",
        "idProducto",
        "nuPorcentajeCalidad",
        "nuNivelAtencion",
        "nuEficiencia",
        "nuRetencion",
        "nuRegistroBajas"
    ],
    "default_fields_na": ["idProducto"]
    
}
############################################
auxBonoObjetivoGeograficoTSD = {
    "structure_init": {
        "dsNegocio":str,
        "idCanal":str,
        "dsCanal":str,
        "PayeeID":str,
        "dsEntidad":str,
        "dsCluster":str,
        "dsZonal":str,
        "nuObjetivo":str,
        "nuBonoCluster":str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\BonoGastoFijoGeografico.xlsx",
    "structure_date": [
        "fePeriodo"
        ],
    "order_import" : [
        "dsNegocio",
        "fePeriodo",
        "idCanal",
        "dsCanal",
        "PayeeID",
        "dsEntidad",
        "dsCluster",
        "dsZonal",
        "nuObjetivo",
        "nuBonoCluster"
    ]

}

############################################

Penalidad_MovilFS =  {
    "hash": {
        "encode": True,
        "structure_hash": [
            "dsPeriodoCarga",
            "dsIdTipoPenalidad",
            "PayeeId",
            "dsCodCan", 
            "nuDias",
            "dsTelefono"]
    },
    "order_import" : [
        "idHash",
        "feCarga",
        "dsPeriodoCarga",
        "dsIdTipoPenalidad",
        "dsSegmentoCliente",
        "PayeeId",
        "dsCodCan",
        "dsCodEnt",
        "dsCodPuntoVenta",
        "dsZonal",
        "feBajaTx",
        "dsAnexo",
        "dsTelefono",
        "dsCodCam",
        "dsCam",
        "dsCodPlan",
        "dsPlan",
        "dsCodVendedor",
        "dsNomVendedor",
        "dsCodCliente",
        "dsNomCliente",
        "dsTipoAlta",
        "dsIndicaAsesor",
        "dsOperacion",
        "dsObservacion",
        "nuMontoComision",
        "nuMontoBono",
        "nuMontoPenalidad",
        "dsNomFuente",
        "dsFamiliaCampania",
        "nuDias",
        "feContado",
        "feLiq",
        "feTx",
        "nuArpu",
        "nuCFDestino",
        "dsTipoBase",
        "nuFactor"
    ],
    "default_fields_0": [
        "dsSegmentoCliente",
        "PayeeId",
        "dsZonal",
        "dsAnexo",
        "dsTelefono",
        "dsCodPlan",
        "dsPlan",
        "dsCodVendedor",
        "dsNomVendedor",
        "dsCodCliente",
        "dsNomCliente",
        "dsIndicaAsesor",
        "dsOperacion",
        "nuMontoComision",
        "nuMontoBono",
        "nuMontoPenalidad"
        ],
    "default_fields_blank": [
        "dsObservacion",
        "dsFamiliaCampania"
    ],
    "new_fields":{
        "feBajaTx":"01/01/1900",
        "feContado":"01/01/1900",
        "feLiq":"01/01/1900",
        "nuArpu":"0",
        "nuCFDestino":"0",
        "dsTipoBase":"ORDENES",
        "nuFactor":"0",
        "dsCodCam":"0",
        "dsCam":"0"
    }
}

PenalventaterminalesFS = {
    "structure_init": {
        "periodocarga":str,
        "idtipopenalidad":str,
        "SegmentoCliente":str,
        "Payeeid":str,
        "CodCan":str,
        "CodEnt":str,
        "CodPuntoVenta":str,
        "Zonal":str,
        "Anexo":str,
        "Telefono":str,
        "CodCam":str,
        "DesCam":str,
        "CodPlan":str,
        "DesPlan":str,
        "CodVendedor":str,
        "Nomvendedor":str,
        "CodCliente":str,
        "NomCliente":str,
        "Tipoalta":str,
        "IndicaAsesor":str,
        "Operación":str,
        "Observacion":str,
        "MontoComision":str,
        "MontoBono":str,
        "MontoPenalidad":str,
        "NomFuente":str,
        "FamiliaCampania":str   
    },
    "file_path": f"..\\..\\Fuentes\\Liquidacion\\PenalventaterminalesFS.xlsx",
    "structure_date": [
        "Fechatx"
        ],  
    "structure_final": {
        "periodocarga":"dsPeriodoCarga",
        "idtipopenalidad":"dsIdTipoPenalidad",
        "SegmentoCliente":"dsSegmentoCliente",
        "Payeeid":"PayeeId",
        "CodCan":"dsCodCan",
        "CodEnt":"dsCodEnt",
        "CodPuntoVenta":"dsCodPuntoVenta",
        "Zonal":"dsZonal",
        "Anexo":"dsAnexo",
        "Telefono":"dsTelefono",
        "CodCam":"dsCodCam",
        "DesCam":"dsCam",
        "CodPlan":"dsCodPlan",
        "DesPlan":"dsPlan",
        "CodVendedor":"dsCodVendedor",
        "Nomvendedor":"dsNomVendedor",
        "CodCliente":"dsCodCliente",
        "NomCliente":"dsNomCliente",
        "Tipoalta":"dsTipoAlta",
        "IndicaAsesor":"dsIndicaAsesor",
        "Operación":"dsOperacion",
        "Observacion":"dsObservacion",
        "MontoComision":"nuMontoComision",
        "MontoBono":"nuMontoBono",
        "MontoPenalidad":"nuMontoPenalidad",
        "NomFuente":"dsNomFuente",
        "FamiliaCampania":"dsFamiliaCampania",
        "Fechatx":"feTx"   
    }
}


penalPostsinExp_FS = {
    "structure_init": {
        "periodocarga" : str,
        "IDTIPOPENALIDAD": str,
        "SEGMENTOCLIENTE": str,
        "PAYEEID": str,
        "CODCAN": str,
        "CODENT": str,
        "CODPUNTOVENTA": str,
        "ZONAL": str,
        "ANEXO": str,
        "TELEFONO": str,
        "CODCAM": str,
        "DESCAM": str,
        "CODPLAN": str,
        "DESPLAN": str,
        "CODVENDEDOR": str,
        "NOMVENDEDOR": str,
        "CODCLIENTE": str,
        "NOMCLIENTE": str,
        "TIPOALTA": str,
        "INDICAASESOR": str,
        "OPERACIÓN": str,
        "OBSERVACION": str,
        "MONTOCOMISION": str,
        "MONTOBONO": str,
        "MONTOPENALIDAD": str,
        "NOMFUENTE": str,
        "FAMILIACAMPANIA": str
    },
    "file_path": f"..\\..\\Fuentes\\Riesgo_Crediticio\\penalPostsinExp_FS.xlsx",
    "structure_date": [
        "FECHATX"
        ],  
    "structure_final": {
        "periodocarga" : "dsPeriodoCarga",
        "IDTIPOPENALIDAD": "dsIdTipoPenalidad",
        "SEGMENTOCLIENTE": "dsSegmentoCliente",
        "PAYEEID": "PayeeId",
        "CODCAN": "dsCodCan",
        "CODENT": "dsCodEnt",
        "CODPUNTOVENTA": "dsCodPuntoVenta",
        "ZONAL": "dsZonal",
        "ANEXO": "dsAnexo",
        "TELEFONO": "dsTelefono",
        "CODCAM": "dsCodCam",
        "DESCAM": "dsCam",
        "CODPLAN": "dsCodPlan",
        "DESPLAN": "dsPlan",
        "CODVENDEDOR": "dsCodVendedor",
        "NOMVENDEDOR": "dsNomVendedor",
        "CODCLIENTE": "dsCodCliente",
        "NOMCLIENTE": "dsNomCliente",
        "TIPOALTA": "dsTipoAlta",
        "INDICAASESOR": "dsIndicaAsesor",
        "OPERACIÓN": "dsOperacion",
        "OBSERVACION": "dsObservacion",
        "MONTOCOMISION": "nuMontoComision",
        "MONTOBONO": "nuMontoBono",
        "MONTOPENALIDAD": "nuMontoPenalidad",
        "NOMFUENTE": "dsNomFuente",
        "FAMILIACAMPANIA": "dsFamiliaCampania",
        "FECHATX":"feTx" 
    }
}


penalcobrocuotainicialfinanciamiento = {
    "structure_init": {
        "periodocarga":str,
        "idtipopenalidad":str,
        "SegmentoCliente":str,
        "Payeeid":str,
        "CodCan":str,
        "CodEnt":str,
        "CodPuntoVenta":str,
        "Zonal":str,
        "Anexo":str,
        "Telefono":str,
        "CodCam":str,
        "DesCam":str,
        "CodPlan":str,
        "DesPlan":str,
        "CodVendedor":str,
        "Nomvendedor":str,
        "CodCliente":str,
        "NomCliente":str,
        "Tipoalta":str,
        "IndicaAsesor":str,
        "Operación":str,
        "Observacion":str,
        "MontoComision":str,
        "MontoBono":str,
        "MontoPenalidad":str,
        "NomFuente":str,
        "FamiliaCampania":str   
    },
    "file_path": f"..\\..\\Fuentes\\Riesgo_Crediticio\\penalcobrocuotainicialfinanciamiento.xlsx",
    "structure_date": [
        "Fechatx"
        ],  
    "structure_final": {
        "periodocarga":"dsPeriodoCarga",
        "idtipopenalidad":"dsIdTipoPenalidad",
        "SegmentoCliente":"dsSegmentoCliente",
        "Payeeid":"PayeeId",
        "CodCan":"dsCodCan",
        "CodEnt":"dsCodEnt",
        "CodPuntoVenta":"dsCodPuntoVenta",
        "Zonal":"dsZonal",
        "Anexo":"dsAnexo",
        "Telefono":"dsTelefono",
        "CodCam":"dsCodCam",
        "DesCam":"dsCam",
        "CodPlan":"dsCodPlan",
        "DesPlan":"dsPlan",
        "CodVendedor":"dsCodVendedor",
        "Nomvendedor":"dsNomVendedor",
        "CodCliente":"dsCodCliente",
        "NomCliente":"dsNomCliente",
        "Tipoalta":"dsTipoAlta",
        "IndicaAsesor":"dsIndicaAsesor",
        "Operación":"dsOperacion",
        "Observacion":"dsObservacion",
        "MontoComision":"nuMontoComision",
        "MontoBono":"nuMontoBono",
        "MontoPenalidad":"nuMontoPenalidad",
        "NomFuente":"dsNomFuente",
        "FamiliaCampania":"dsFamiliaCampania",
        "Fechatx":"feTx"   
    }
}


PenalcredibiometriaPrePost = {
    "structure_init": {
        "periodocarga":str,
        "idtipopenalidad":str,
        "SegmentoCliente":str,
        "Payeeid":str,
        "CodCan":str,
        "CodEnt":str,
        "CodPuntoVenta":str,
        "Zonal":str,
        "Anexo":str,
        "Telefono":str,
        "CodCam":str,
        "DesCam":str,
        "CodPlan":str,
        "DesPlan":str,
        "CodVendedor":str,
        "Nomvendedor":str,
        "CodCliente":str,
        "NomCliente":str,
        "Tipoalta":str,
        "IndicaAsesor":str,
        "Operación":str,
        "Observacion":str,
        "MontoComision":str,
        "MontoBono":str,
        "MontoPenalidad":str,
        "NomFuente":str,
        "FamiliaCampania":str   
    },
    "file_path": f"..\\..\\Fuentes\\Prevencion_Fraude\\PenalcredibiometriaPrePost.xlsx",
    "structure_date": [
        "Fechatx"
        ],  
    "structure_final": {
        "periodocarga":"dsPeriodoCarga",
        "idtipopenalidad":"dsIdTipoPenalidad",
        "SegmentoCliente":"dsSegmentoCliente",
        "Payeeid":"PayeeId",
        "CodCan":"dsCodCan",
        "CodEnt":"dsCodEnt",
        "CodPuntoVenta":"dsCodPuntoVenta",
        "Zonal":"dsZonal",
        "Anexo":"dsAnexo",
        "Telefono":"dsTelefono",
        "CodCam":"dsCodCam",
        "DesCam":"dsCam",
        "CodPlan":"dsCodPlan",
        "DesPlan":"dsPlan",
        "CodVendedor":"dsCodVendedor",
        "Nomvendedor":"dsNomVendedor",
        "CodCliente":"dsCodCliente",
        "NomCliente":"dsNomCliente",
        "Tipoalta":"dsTipoAlta",
        "IndicaAsesor":"dsIndicaAsesor",
        "Operación":"dsOperacion",
        "Observacion":"dsObservacion",
        "MontoComision":"nuMontoComision",
        "MontoBono":"nuMontoBono",
        "MontoPenalidad":"nuMontoPenalidad",
        "NomFuente":"dsNomFuente",
        "FamiliaCampania":"dsFamiliaCampania",
        "Fechatx":"feTx"   
    }
}


#********************* Nuevas fuentes *********************



PenalFraudFS = {
    "structure_init": {
        "IdHash": str,
        "periodocarga": str,
        "fechacarga": str,
        "idtipopenalidad": str,
        "Payeeid": str,
        "CodCan": str,
        "CodEnt": str,
        "CodPuntoVenta": str,
        "Zonal": str,
        "Fechatx": str,
        "Fechabajatx": str,
        "FechaContacto": str,
        "FechaLiq": str,
        "NumDias": str,
        "Anexo": str,
        "Telefono": str,
        "CodCam": str,
        "DesCam": str,
        "CodPlan": str,
        "DesPlan": str,
        "FamiliaCampania": str,
        "CodVendedor": str,
        "Nomvendedor": str,
        "CodCliente": str,
        "NomCliente": str,
        "SegmentoCliente": str,
        "Tipoalta": str,
        "IndicaAsesor": str,
        "Operación": str,
        "Observacion": str,
        "MontoComision": str,
        "MontoBono": str,
        "MontoPenalidad": str,
        "NomFuente": str
    },
    "file_path": f"..\\..\\Fuentes\\Prevencion_Fraude\\PenalFraudFS.xlsx",
    "structure_date": [
        "Fechatx", "Fechabajatx", "FechaContacto", "FechaLiq"
    ],
    "structure_final": {
        "IdHash": "dsIdHash",
        "periodocarga": "dsPeriodoCarga",
        "fechacarga": "feCarga",
        "idtipopenalidad": "dsIdTipoPenalidad",
        "Payeeid": "PayeeId",
        "CodCan": "dsCodCan",
        "CodEnt": "dsCodEnt",
        "CodPuntoVenta": "dsCodPuntoVenta",
        "Zonal": "dsZonal",
        "Fechatx": "feTx",
        "Fechabajatx": "feBajaTx",
        "FechaContacto": "feContacto",
        "FechaLiq": "feLiq",
        "NumDias": "nuDias",
        "Anexo": "dsAnexo",
        "Telefono": "dsTelefono",
        "CodCam": "dsCodCam",
        "DesCam": "dsCam",
        "CodPlan": "dsCodPlan",
        "DesPlan": "dsPlan",
        "FamiliaCampania": "dsFamiliaCampania",
        "CodVendedor": "dsCodVendedor",
        "Nomvendedor": "dsNomVendedor",
        "CodCliente": "dsCodCliente",
        "NomCliente": "dsNomCliente",
        "SegmentoCliente": "dsSegmentoCliente",
        "Tipoalta": "dsTipoAlta",
        "IndicaAsesor": "dsIndicaAsesor",
        "Operación": "dsOperacion",
        "Observacion": "dsObservacion",
        "MontoComision": "nuMontoComision",
        "MontoBono": "nuMontoBono",
        "MontoPenalidad": "nuMontoPenalidad",
        "NomFuente": "dsNomFuente"
    }
}


PenalComparticionUsu = {
    "structure_init": {
        "IdHash": str,
        "periodocarga": str,
        "fechacarga": str,
        "idtipopenalidad": str,
        "Payeeid": str,
        "CodCan": str,
        "CodEnt": str,
        "CodPuntoVenta": str,
        "Zonal": str,
        "Fechatx": str,
        "Fechabajatx": str,
        "FechaContacto": str,
        "FechaLiq": str,
        "NumDias": str,
        "Anexo": str,
        "Telefono": str,
        "CodCam": str,
        "DesCam": str,
        "CodPlan": str,
        "DesPlan": str,
        "FamiliaCampania": str,
        "CodVendedor": str,
        "Nomvendedor": str,
        "CodCliente": str,
        "NomCliente": str,
        "SegmentoCliente": str,
        "Tipoalta": str,
        "IndicaAsesor": str,
        "Operación": str,
        "Observacion": str,
        "MontoComision": str,
        "MontoBono": str,
        "MontoPenalidad": str,
        "NomFuente": str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\PenalComparticionUsu.xlsx",
    "structure_date": [
        "Fechatx", "Fechabajatx", "FechaContacto", "FechaLiq"
    ],
    "structure_final": {
        "IdHash": "dsIdHash",
        "periodocarga": "dsPeriodoCarga",
        "fechacarga": "feCarga",
        "idtipopenalidad": "dsIdTipoPenalidad",
        "Payeeid": "PayeeId",
        "CodCan": "dsCodCan",
        "CodEnt": "dsCodEnt",
        "CodPuntoVenta": "dsCodPuntoVenta",
        "Zonal": "dsZonal",
        "Fechatx": "feTx",
        "Fechabajatx": "feBajaTx",
        "FechaContacto": "feContacto",
        "FechaLiq": "feLiq",
        "NumDias": "nuDias",
        "Anexo": "dsAnexo",
        "Telefono": "dsTelefono",
        "CodCam": "dsCodCam",
        "DesCam": "dsCam",
        "CodPlan": "dsCodPlan",
        "DesPlan": "dsPlan",
        "FamiliaCampania": "dsFamiliaCampania",
        "CodVendedor": "dsCodVendedor",
        "Nomvendedor": "dsNomVendedor",
        "CodCliente": "dsCodCliente",
        "NomCliente": "dsNomCliente",
        "SegmentoCliente": "dsSegmentoCliente",
        "Tipoalta": "dsTipoAlta",
        "IndicaAsesor": "dsIndicaAsesor",
        "Operación": "dsOperacion",
        "Observacion": "dsObservacion",
        "MontoComision": "nuMontoComision",
        "MontoBono": "nuMontoBono",
        "MontoPenalidad": "nuMontoPenalidad",
        "NomFuente": "dsNomFuente"
    }
}


PenalMalOfrecimiento = {
    "structure_init": {
        "IdHash": str,
        "periodocarga": str,
        "fechacarga": str,
        "idtipopenalidad": str,
        "Payeeid": str,
        "CodCan": str,
        "CodEnt": str,
        "CodPuntoVenta": str,
        "Zonal": str,
        "Fechatx": str,
        "Fechabajatx": str,
        "FechaContacto": str,
        "FechaLiq": str,
        "NumDias": str,
        "Anexo": str,
        "Telefono": str,
        "CodCam": str,
        "DesCam": str,
        "CodPlan": str,
        "DesPlan": str,
        "FamiliaCampania": str,
        "CodVendedor": str,
        "Nomvendedor": str,
        "CodCliente": str,
        "NomCliente": str,
        "SegmentoCliente": str,
        "Tipoalta": str,
        "IndicaAsesor": str,
        "Operación": str,
        "Observacion": str,
        "MontoComision": str,
        "MontoBono": str,
        "MontoPenalidad": str,
        "NomFuente": str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\PenalMalOfrecimiento.xlsx",
    "structure_date": [
        "Fechatx", "Fechabajatx", "FechaContacto", "FechaLiq"
    ],
    "structure_final": {
        "IdHash": "dsIdHash",
        "periodocarga": "dsPeriodoCarga",
        "fechacarga": "feCarga",
        "idtipopenalidad": "dsIdTipoPenalidad",
        "Payeeid": "PayeeId",
        "CodCan": "dsCodCan",
        "CodEnt": "dsCodEnt",
        "CodPuntoVenta": "dsCodPuntoVenta",
        "Zonal": "dsZonal",
        "Fechatx": "feTx",
        "Fechabajatx": "feBajaTx",
        "FechaContacto": "feContacto",
        "FechaLiq": "feLiq",
        "NumDias": "nuDias",
        "Anexo": "dsAnexo",
        "Telefono": "dsTelefono",
        "CodCam": "dsCodCam",
        "DesCam": "dsCam",
        "CodPlan": "dsCodPlan",
        "DesPlan": "dsPlan",
        "FamiliaCampania": "dsFamiliaCampania",
        "CodVendedor": "dsCodVendedor",
        "Nomvendedor": "dsNomVendedor",
        "CodCliente": "dsCodCliente",
        "NomCliente": "dsNomCliente",
        "SegmentoCliente": "dsSegmentoSegmentoCliente",
        "Tipoalta": "dsTipoAlta",
        "IndicaAsesor": "dsIndicaAsesor",
        "Operación": "dsOperacion",
        "Observacion": "dsObservacion",
        "MontoComision": "nuMontoComision",
        "MontoBono": "nuMontoBono",
        "MontoPenalidad": "nuMontoPenalidad",
        "NomFuente": "dsNomFuente"
    }
}


PenaBajaOportunaUsuarios = {
    "structure_init": {
        "Ticket numero": str,
        "Canal Comercial": str,
        "canal amdocs": str,
        "Canal Comisionable": str,
        "Solicitante": str,
        "Fecha ticket": str,
        "Tipo doc": str,
        "Numero doc": str,
        "Paterno": str,
        "Materno": str,
        "Nombres": str,
        "Empresa": str,
        "Fecha de cese": str,
        "Días de Notificación": str
    },
    "file_path": f"..\\..\\Fuentes\\Comisiones\\PenaBajaOportunaUsuarios.xlsx",
    "structure_date": [
        "Fecha ticket", "Fecha de cese"
    ],
    "structure_final": {
        "Ticket numero": "dsTicketNumero",
        "Canal Comercial": "dsCanalComercial",
        "canal amdocs": "dsCanalAmdocs",
        "Canal Comisionable": "dsCanalComisionable",
        "Solicitante": "dsSolicitante",
        "Fecha ticket": "feTicket",
        "Tipo doc": "dsTipoDoc",
        "Numero doc": "dsNumeroDoc",
        "Paterno": "dsPaterno",
        "Materno": "dsMaterno",
        "Nombres": "dsNombres",
        "Empresa": "dsEmpresa",
        "Fecha de cese": "feCese",
        "Días de Notificación": "nuDiasNotificacion"
    }
}


PenalIncumplimiento_FSFija = {
    "structure_init": {
        "idHash": str,
        "feCarga": str,
        "dsPeriodoCarga": str,
        "idOrdenOrigen": str,
        "idOrdenDestino": str,
        "idAccionOrden": str,
        "idSuscriber": str,
        "dsCodTipoOrden": str,
        "IdTipoPenalidad": str,
        "dsTipoPenalidad": str,
        "DsProductoAlta": str,
        "dsFamilia": str,
        "dsEstado": str,
        "idCanalComisionUsu": str,
        "dsZonal": str,
        "dsVendedor": str,
        "dsPtoVentaId": str,
        "dsSegVendedor": str,
        "PayeeId": str,
        "dsMsisdn": str,
        "feTX": str,
        "fec_alta": str,
        "feBajaTx": str,
        "nuDiasFeAltaFeBaja": str,
        "nuArpu": str,
        "nuComision": str,
        "dsObservaciones": str,
        "dsArchivo": str,
        "nuMontoPenalidad": str
    },
    "file_path": f"..\\..\\Fuentes\\Planificacion_B2C\\PenalIncumplimiento_FSFija.xlsx",
    "structure_date": [
        "feCarga", "feTX", "fec_alta", "feBajaTx"
    ],
    "structure_final": {
        "idHash": "dsIdHash",
        "feCarga": "feCarga",
        "dsPeriodoCarga": "dsPeriodoCarga",
        "idOrdenOrigen": "dsIdOrdenOrigen",
        "idOrdenDestino": "dsIdOrdenDestino",
        "idAccionOrden": "dsIdAccionOrden",
        "idSuscriber": "dsIdSuscriber",
        "dsCodTipoOrden": "dsCodTipoOrden",
        "IdTipoPenalidad": "dsIdTipoPenalidad",
        "dsTipoPenalidad": "dsTipoPenalidad",
        "DsProductoAlta": "dsProductoAlta",
        "dsFamilia": "dsFamilia",
        "dsEstado": "dsEstado",
        "idCanalComisionUsu": "dsIdCanalComisionUsu",
        "dsZonal": "dsZonal",
        "dsVendedor": "dsVendedor",
        "dsPtoVentaId": "dsPtoVentaId",
        "dsSegVendedor": "dsSegVendedor",
        "PayeeId": "PayeeId",
        "dsMsisdn": "dsMsisdn",
        "feTX": "feTx",
        "fec_alta": "feAlta",
        "feBajaTx": "feBajaTx",
        "nuDiasFeAltaFeBaja": "nuDiasAltaBaja",
        "nuArpu": "nuArpu",
        "nuComision": "nuComision",
        "dsObservaciones": "dsObservaciones",
        "dsArchivo": "dsArchivo",
        "nuMontoPenalidad": "nuMontoPenalidad"
    }
}



