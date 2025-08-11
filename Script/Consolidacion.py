
from modules.imports import *
import warnings

def main():
    warnings.filterwarnings("ignore", category=UserWarning, message="Could not infer format*")
    # Suprimir las advertencias específicas de pandas
    warnings.simplefilter("ignore")

    # Limpiando carpeta Output
    eliminar_archivos("../Output")
    
    # Grupo 01
    consolidar_Penalidad_FijaFS()
    consolidar_BonoGastoFijoCobertura()
    consolidar_BonoGastoFijoPeso()
    # consolidar_MaestraCuotaNegociosTSD()
    consolidar_ObjetivosRetenciones()
    consolidar_PorcentajeCalidadEntidad()
    #### consolidar_auxBonoObjetivoGeograficoTSD()
    consolidar_Penalidad_MovilFS()

    # Grupo 02
    consolidar_MaestraCarteraNegociosMovilCAEQ()
    consolidar_maestrasegmentonegociosfija()
    consolidar_SEGMENTO()
    consolidar_tsdPagoDiferido()

    # Grupo 03
    #consolidar_ConsolidadoFija()

    # # Grupo 04
    #consolidar_tsdPenalidadFija()

    # Grupo 05
    consolidar_BonoGastoFijoCoberturaPDV()
    consolidar_BonoGastoFijoEfectividadAltas()
    consolidar_BonoGastoFijoPDV()
    consolidar_RetiroPenalCorrectiva_FSFija()

    # Grupo 06
    consolidar_auxCoberturaNodosCobranzas()
    consolidar_CuotaBonoCaptura()
    consolidar_BonoGastoFijoCoberturaACE()

    # Grupo 07
    consolidar_AuxBlindaje()
    consolidar_BAM_B2B()
    consolidar_CIERRE_BLINDAJE()
    consolidar_Financiamiento_Payjoy()
    consolidar_FuenteTopeBonoBlindaje()
    consolidar_Ventas_iphone15()


    # Grupo 08
    consolidar_BajasModuladorCazador_Fija()
    consolidar_BajasModuladorCazador_Movil()
    consolidar_TipoCategoriaCazadores()


    # Transferencia sftp
    # transferencia_cognos()

if __name__ == "__main__":
    main()

