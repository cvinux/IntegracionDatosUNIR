
from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *



def validar_PenalventaterminalesFS(checklist):

    PenalventaterminalesFS = formato.grupo_01.PenalventaterminalesFS

    return validar_fuente("Penalidad_MovilFS",PenalventaterminalesFS, checklist)

def validar_penalPostsinExp_FS(checklist):

    penalPostsinExp_FS = formato.grupo_01.penalPostsinExp_FS

    return validar_fuente("Penalidad_MovilFS",penalPostsinExp_FS, checklist)

def validar_penalcobrocuotainicialfinanciamiento(checklist):

    penalcobrocuotainicialfinanciamiento = formato.grupo_01.penalcobrocuotainicialfinanciamiento

    return validar_fuente("Penalidad_MovilFS",penalcobrocuotainicialfinanciamiento, checklist)


def validar_PenalcredibiometriaPrePost(checklist):

    PenalcredibiometriaPrePost = formato.grupo_01.PenalcredibiometriaPrePost

    return validar_fuente("Penalidad_MovilFS",PenalcredibiometriaPrePost, checklist)
