from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_CIERRE_BLINDAJE(checklist):

    CIERRE_BLINDAJE = formato.grupo_07.CIERRE_BLINDAJE

    return validar_fuente("CIERRE_BLINDAJE",CIERRE_BLINDAJE, checklist)