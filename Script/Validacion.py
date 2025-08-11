
from modules.imports import *
import warnings

def main():
    warnings.filterwarnings("ignore", category=UserWarning, message="Could not infer format*")
    
    
    checklist = []

    # Grupo 01

    # Penalidad_FijaFS
    checklist = validar_PenalMigraDown_FSFija(checklist)
    checklist = validar_PenalFraud_FSFija(checklist)
    checklist = validar_PenalPreventiva_FSFija(checklist)
    checklist = validar_PenalBaja_x_Alta_B2B_FSFija(checklist)

    # BonoGastoFijoCobertura
    checklist = validar_BonoGastoFijoCobertura(checklist)

    # BonoGastoFijoPeso
    checklist = validar_BonoGastoFijoPesoB2C(checklist)
    checklist = validar_BonoGastoFijoPesoB2B(checklist)

    # MaestraCuotaNegociosTSD
    # checklist = validar_BonoGestionneg(checklist)
    # checklist = validar_fijaingre(checklist)

    # ObjetivosRetenciones
    checklist = validar_ObjetivosRetenciones(checklist)

    # PorcentajeCalidadEntidad
    checklist = validar_PorcentajeCalidadEntidad(checklist)

    # # consolidar_auxBonoObjetivoGeograficoTSD() # NO VALIDAR IMPLEMENTAR

    # Penalidad_MovilFS
    checklist = validar_PenalventaterminalesFS(checklist)
    checklist = validar_penalPostsinExp_FS(checklist)
    checklist = validar_penalcobrocuotainicialfinanciamiento(checklist)
    checklist = validar_PenalcredibiometriaPrePost(checklist)


    # Grupo 02

    # MaestraCarteraNegociosMovilCAEQ
    # checklist = validar_MaestraCarteraNegociosMovilCAEQ(checklist)

    # maestrasegmentonegociosfija
    checklist = validar_maestrasegmentonegociosfija(checklist)
    
    # SEGMENTO
    checklist = validar_SEGMENTO(checklist)

    # tsdPagoDiferido
    checklist = validar_PagoDiferidoFija(checklist)
    checklist = validar_PagoDiferidoMovil(checklist)

    # Grupo 03

    # ConsolidadoFija
    checklist = validar_avanzados(checklist)
    checklist = validar_maestrasegmentonegociosfija_CF(checklist)
    checklist = validar_retenciones_bajas(checklist)
    checklist = validar_retenciones_migras(checklist)
    checklist = validar_Altas(checklist)
    checklist = validar_Playas(checklist)
    checklist = validar_Oferta_premium_sva_Res(checklist)
    checklist = validar_pdv_RES(checklist)
    checklist = validar_Bachero(checklist)
    checklist = validar_Decos_Adicionales(checklist)

    # Grupo 04
    # tsdPenalidadFija
    checklist = validar_tsdPenalidadFija(checklist)
    # checklist = validar_ConsolidadoFija(checklist)
    checklist = validar_ConsolidadoFija_N1(checklist)
    checklist = validar_ConsolidadoFija_N2(checklist)
    checklist = validar_ConsolidadoFija_N3(checklist)

    # Grupo 05
    # BonoGastoFijoCoberturaPDV
    checklist = validar_BonoGastoFijoCoberturaPDV(checklist)

    # BonoGastoFijoEfectividadAltas
    checklist = validar_BonoGastoFijoEfectividadAltas(checklist)

    # BonoGastoFijoPDV
    checklist = validar_BonoGastoFijoPDV(checklist)
    checklist = validar_SIAM(checklist)

    # consolidar_RetiroPenalCorrectiva_FSFija
    checklist = validar_RetiroPenalCorrectiva_FSFija(checklist)

    # Grupo 06
    # consolidar_auxCoberturaNodosCobranzas
    checklist = validar_auxCoberturaNodosCobranzas(checklist)

    # consolidar_BonoGastoFijoCoberturaACE
    checklist = validar_BonoGastoFijoCoberturaACE(checklist)

    # consolidar_CuotaBonoCaptura
    checklist = validar_CuotaBonoCaptura(checklist)

    # Grupo 07

    checklist = validar_AuxBlindaje(checklist)
    checklist = validar_BAM_B2B(checklist)
    checklist = validar_CIERRE_BLINDAJE(checklist)
    checklist = validar_Financiamiento_Payjoy(checklist)
    checklist = validar_FuenteTopeBonoBlindaje(checklist)
    checklist = validar_Ventas_iphone15(checklist)

    # Grupo 08
    checklist = validar_BajasModuladorCazador_Fija(checklist)
    checklist = validar_BajasModuladorCazador_Movil(checklist)
    checklist = validar_TipoCategoriaCazadores(checklist)

    # Creacion de tabla para correo estatus
    df_tmp = crear_estructura_tabla_validacion(checklist)
    
    crear_control_status(df_tmp)




if __name__ == "__main__":
    main()

