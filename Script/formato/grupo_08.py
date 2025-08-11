BajasModuladorCazador_Fija = {
    "file_path": r"..\..\Fuentes\Planificacion_B2B\BajasModuladorCazador_Fija.csv",
    "delimiter": "|",
    "structure_init": {
        "fePeriodo": str,
        "Gestion": str,
        "IN_SERVICE_ID": str,
        "TV_SERVICE_ID": str,
        "TELEFONO": str,
        "IN_SUBSCRIBER_KEY": str,
        "TV_SUBSCRIBER_KEY": str,
        "LN_SUBSCRIBER_KEY": str,
        "ORDER_KEY_ALTA": str,
        "ORDER_KEY_BAJA": str,
        "PERIODO_BAJA": str,
        "FECHA_BAJA": str,
        "TIPO_BAJA": str,
        "TIPOLOGIA_BAJA": str,
        "BUNDLE_LOBS_ORIGEN": str,
        "BUNDLE_LOBS_DESTINO": str,
        "CF_PLAN_ORIGEN": str,
        "CF_PLAN_DESTINO": str,
        "INGRESO": str
    },
    "structure_final": {
        "fePeriodo": "periodocarga",
        "Gestion": "Gestion",
        "IN_SERVICE_ID": "InServiceId",
        "TV_SERVICE_ID": "TvServiceId",
        "TELEFONO": "Telefono",
        "IN_SUBSCRIBER_KEY": "InSubscriberKey",
        "TV_SUBSCRIBER_KEY": "TvSubscriberKey",
        "LN_SUBSCRIBER_KEY": "LnSubscriberKey",
        "ORDER_KEY_ALTA": "OrderKeyAlta",
        "ORDER_KEY_BAJA": "OrderKeyBaja",
        "PERIODO_BAJA": "PeriodoBaja",
        "FECHA_BAJA": "FechaBaja",
        "TIPO_BAJA": "TipoBaja",
        "TIPOLOGIA_BAJA": "TipologiaBaja",
        "BUNDLE_LOBS_ORIGEN": "BundleOrigen",
        "BUNDLE_LOBS_DESTINO": "BundleDestino",
        "CF_PLAN_ORIGEN": "PlanOrigen",
        "CF_PLAN_DESTINO": "PlanDestino",
        "INGRESO": "Ingreso"
    },
    "structure_date": ["FECHA_BAJA"],
    "order_import": [
        "periodocarga", "Gestion", "InServiceId", "TvServiceId", "Telefono", "InSubscriberKey",
        "TvSubscriberKey", "LnSubscriberKey", "OrderKeyAlta", "OrderKeyBaja", "PeriodoBaja", "FechaBaja",
        "TipoBaja", "TipologiaBaja", "BundleOrigen", "BundleDestino", "PlanOrigen", "PlanDestino", "Ingreso"
    ],
    "new_fields": {
        "Id": "1"
    }
}



BajasModuladorCazador_Movil = {
    "file_path": r"..\..\Fuentes\Planificacion_B2B\BajasModuladorCazador_Movil.csv",
    "delimiter": "|",
    "structure_init": {
        "fePeriodo": str,
        "Gestion": str,
        "Telefono": str,
        "SuscriberId": str,
        "Periodo_Baja": str,
        "Fecha_Baja": str,
        "Tipo_BAJA": str,
        "CF_INGRESOS": str
    },
    "structure_final": {
        "fePeriodo": "fePeriodo",
        "Gestion": "Gestion",
        "IN_SERVICE_ID": "IN_SERVICE_ID",
        "Telefono": "Telefono",
        "SuscriberId": "SuscriberId",
        "Periodo_Baja": "Periodo_Baja",
        "Fecha_Baja": "Fecha_Baja",
        "Tipo_BAJA": "Tipo_BAJA",
        "CF_INGRESOS": "CF_INGRESOS"
    },
    "structure_date": ["Fecha_Baja"],
    "order_import": [
        "fePeriodo","Gestion","Telefono","SuscriberId","Periodo_Baja","Fecha_Baja","Tipo_BAJA","CF_INGRESOS"
    ],

    "new_fields": {
        "Id": "1"
    }
}



TipoCategoriaCazadores = {
    "file_path": r"..\..\Fuentes\Planificacion_B2B\TipoCategoriaCazadores.csv",
    "delimiter": "|",
    "structure_init": {
        "fePeriodo": str,
        "idCanal": str,
        "Canal": str,
        "Ruc": str,
        "RazonSocial": str,
        "dsCategoria": str
    },
    "structure_final": {
        "fePeriodo": "fePeriodo",
        "idCanal": "idCanal",
        "Canal": "Canal",
        "Ruc": "Ruc",
        "RazonSocial": "RazonSocial",
        "dsCategoria": "dsCategoria"
    },
    "structure_date": [],
    "order_import": [
        "fePeriodo","idCanal","Canal","Ruc","RazonSocial","dsCategoria"
    ],

    "new_fields": {
        "Id": "1"
    }
}