from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_avanzados(checklist):

    avanzados = formato.grupo_03.avanzados

    return validar_fuente("ConsolidadoFija",avanzados, checklist)

def validar_maestrasegmentonegociosfija_CF(checklist):

    maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

    return validar_fuente("ConsolidadoFija",maestrasegmentonegociosfija, checklist, extension="txt")

def validar_retenciones_bajas(checklist):

    retenciones_bajas = formato.grupo_03.retenciones_bajas

    return validar_fuente("ConsolidadoFija",retenciones_bajas, checklist, extension="txt",delimiter='\t')

def validar_retenciones_migras(checklist):

    retenciones_migras = formato.grupo_03.retenciones_migras

    return validar_fuente("ConsolidadoFija",retenciones_migras, checklist, extension="txt",delimiter='\t')

'''def validar_Playas(checklist):

    Playas = formato.grupo_03.PLAYAS

    return validar_fuente("ConsolidadoFija",Playas, checklist, extension="txt",delimiter='\t')

def validar_Altas(checklist):

    Altas = formato.grupo_03.ALTAS

    return validar_fuente("ConsolidadoFija",Altas, checklist, extension="txt",delimiter='\t')
'''
def validar_Oferta_premium_sva_Res(checklist):

    Oferta_premium_sva_Res = formato.grupo_03.Oferta_premium_sva_Res

    return validar_fuente("ConsolidadoFija",Oferta_premium_sva_Res, checklist)

def validar_pdv_RES(checklist):

    pdv_RES = formato.grupo_03.pdv_RES

    return validar_fuente("ConsolidadoFija",pdv_RES, checklist)

def validar_Bachero(checklist):

    Bachero = formato.grupo_03.Bachero

    return validar_fuente("ConsolidadoFija",Bachero, checklist, extension="txt",delimiter='‰')

def validar_Decos_Adicionales(checklist):

    Decos_Adicionales = formato.grupo_03.Decos_Adicionales

    return validar_fuente("ConsolidadoFija",Decos_Adicionales, checklist, extension="csv")

