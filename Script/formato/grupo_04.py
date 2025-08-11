
tsdPenalidadFija = {
    "hash": {
        "encode": True,
        "structure_hash": [
            "Peticion",
            "Telefono",
            "TipoProductoId",
            "OpComercialId", 
            "TipoPenalidadIdNuevo",
            "CanalIdNuevo",
            "Ruc",
            "FechaBajatx",
            "periodocarga",
            "dsDescripcionProducto"]
    },
    "file_path": f"..\\..\\Fuentes\\Comisiones\\Retencionesfijapenalidadbajas.txt",
    "structure_init": {
        "CodCanal_Penal" : str,
        "Ruc_Entidad_Penal": str, 
        "PETICION": str,
        "telefono": str,
        "Baja_Linea": str
    },
    "structure_final": {
        "CodCanal_Penal" : "CanalIdNuevo",
        "Ruc_Entidad_Penal": "Ruc", 
        "PETICION": "Peticion",
        "telefono": "Telefono",
        "Baja_Linea": "Observacion",
        "Fecha":"FechaBajatx"
    },
    "structure_date": ["Fecha"],
    
    "new_fields": {
        "TipoPenalidadIdNuevo" : "8",
        "ProductoIdDestino" : "",
        "TipoProductoId" : "14",
        "Producto" : "N/A",
        "DescProducto" : "",
        "Familia" : "",
        "MpAgrupacionDetalle" : "",
        "Paquete" : "",
        "SubGrupo" : "",
        "Zonal" : "",
        "PtoVentaId" : "",
        "SegVendedor" : "",
        "SegCliente" : "",
        "Mov" : "",
        "CodPromov" : "",
        "CodPromig" : "",
        "OpComercialId" : "3",
        "PeticionBaja" : "",
        "TelefonoBaja" : "",
        "Inscripcion" : "",
        "Fejecucion" : "",
        "FecVenc" : "",
        "FecCancelado" : "",
        "FecArchivo" : "",
        "MDFAlta" : "-",
        "MDFBaja" : "-",
        "Fuente" : "",
        "CoincCont" : "0",
        "Clasificacion" : "",
        "FlatPenalidad" : "",
        "ObsMorosidad" : "",
        "TipoMigracion" : "",
        "Arpu" : "0",
        "Umbral" : "",
        "Archivo" : "BAJASRETENCIONES",
        "Comision" : "0",
        "MontoPenalidad" : "0",
        "dsDescripcionProducto" : "N/A",
        "dsProductoDetalle" : ""

    },

    "default_fields_blank": [
        "Telefono",
        "CanalIdNuevo",
        "Ruc"
    ],
    "default_fields_na": [
        "CanalIdNuevo"
    ],
    "order_import" :[
        "IdHash",
        "fechacarga",
        "periodocarga",
        "TipoPenalidadIdNuevo",
        "ProductoIdDestino",
        "TipoProductoId",
        "Producto",
        "DescProducto",
        "Familia",
        "MpAgrupacionDetalle",
        "Paquete",
        "CanalIdNuevo",
        "Canal",
        "Grupo",
        "SubGrupo",
        "Zonal",
        "PtoVentaId",
        "SegVendedor",
        "SegCliente",
        "Ruc",
        "Mov",
        "CodPromov",
        "CodPromig",
        "OpComercialId",
        "Peticion",
        "PeticionBaja",
        "Telefono",
        "TelefonoBaja",
        "Inscripcion",
        "Mes",
        "FechaTx",
        "FechaBajatx",
        "Fejecucion",
        "FecVenc",
        "FecCancelado",
        "FecArchivo",
        "DiasFeAltaFeBaja",
        "MDFAlta",
        "MDFBaja",
        "Fuente",
        "CoincCont",
        "Clasificacion",
        "FlatPenalidad",
        "ObsMorosidad",
        "TipoMigracion",
        "Arpu",
        "Observacion",
        "Umbral",
        "Archivo",
        "Comision",
        "MontoPenalidad",
        "dsDescripcionProducto",
        "dsProductoDetalle"
    ]
}

ConsolidadoFija = {
    "file_path":f"..\\Output\\ConsolidadoFija.csv",
    "structure_init": {
        "telefono" : str,
        "CanalId": str, 
        "Ruc": str
    },
    "structure_date": ["FechaAlta"],
    "default_fields_blank":[
        "telefono",
        "CanalId",
        "Ruc"
    ]
}

ConsolidadoFija_N1 = {
    "file_path":f"..\\Inputs_Retenciones\\ConsolidadoFija_N-1.csv",
    "structure_init": {
        "telefono" : str,
        "CanalId": str, 
        "Ruc": str
    },
    "structure_date": ["FechaAlta"],
    "default_fields_blank":[
        "telefono",
        "CanalId",
        "Ruc"
    ]
}

ConsolidadoFija_N2 = {
    "file_path":f"..\\Inputs_Retenciones\\ConsolidadoFija_N-2.csv",
    "structure_init": {
        "telefono" : str,
        "CanalId": str, 
        "Ruc": str
    },
    "structure_date": ["FechaAlta"],
    "default_fields_blank":[
        "telefono",
        "CanalId",
        "Ruc"
    ]
}

ConsolidadoFija_N3 = {
    "file_path":f"..\\Inputs_Retenciones\\ConsolidadoFija_N-3.csv",
    "structure_init": {
        "telefono" : str,
        "CanalId": str, 
        "Ruc": str
    },
    "structure_date": ["FechaAlta"],
    "default_fields_blank":[
        "telefono",
        "CanalId",
        "Ruc"
    ]
}
