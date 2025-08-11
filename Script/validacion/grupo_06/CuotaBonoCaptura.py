from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_CuotaBonoCaptura(checklist):

    CuotaBonoCaptura = formato.grupo_06.CuotaBonoCaptura

    return validar_fuente("CuotaBonoCaptura",CuotaBonoCaptura, checklist)
