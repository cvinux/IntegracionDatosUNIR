from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_SEGMENTO(checklist):

    SEGMENTO = formato.grupo_02.SEGMENTO

    return validar_fuente("SEGMENTO",SEGMENTO, checklist,extension="txt")
