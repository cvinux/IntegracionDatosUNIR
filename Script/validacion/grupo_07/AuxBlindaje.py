from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_AuxBlindaje(checklist):

    AuxBlindaje = formato.grupo_07.AuxBlindaje

    return validar_fuente("AuxBlindaje",AuxBlindaje, checklist)
