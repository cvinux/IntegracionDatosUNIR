from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_tsdPenalidadFija(checklist):

    tsdPenalidadFija = formato.grupo_04.tsdPenalidadFija

    return validar_fuente("tsdPenalidadFija",tsdPenalidadFija, checklist, extension="txt",delimiter='\t')

def validar_ConsolidadoFija(checklist):

    ConsolidadoFija = formato.grupo_04.ConsolidadoFija

    return validar_fuente("tsdPenalidadFija",ConsolidadoFija, checklist, extension="csv")

def validar_ConsolidadoFija_N1(checklist):

    ConsolidadoFija_N1 = formato.grupo_04.ConsolidadoFija_N1

    return validar_fuente("tsdPenalidadFija",ConsolidadoFija_N1, checklist, extension="csv")

def validar_ConsolidadoFija_N2(checklist):

    ConsolidadoFija_N2 = formato.grupo_04.ConsolidadoFija_N2

    return validar_fuente("tsdPenalidadFija",ConsolidadoFija_N2, checklist, extension="csv")

def validar_ConsolidadoFija_N3(checklist):

    ConsolidadoFija_N3 = formato.grupo_04.ConsolidadoFija_N3

    return validar_fuente("tsdPenalidadFija",ConsolidadoFija_N3, checklist, extension="csv")
