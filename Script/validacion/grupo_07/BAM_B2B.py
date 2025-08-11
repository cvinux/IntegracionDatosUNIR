from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_BAM_B2B(checklist):

    BAM_B2B = formato.grupo_07.BAM_B2B

    return validar_fuente("BAM_B2B",BAM_B2B, checklist)