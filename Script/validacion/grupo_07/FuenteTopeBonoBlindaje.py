from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_FuenteTopeBonoBlindaje(checklist):

    FuenteTopeBonoBlindaje = formato.grupo_07.FuenteTopeBonoBlindaje

    return validar_fuente("FuenteTopeBonoBlindaje",FuenteTopeBonoBlindaje, checklist)