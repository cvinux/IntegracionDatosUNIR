from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_BonoGastoFijoPDV(checklist):

    BonoGastoFijoPDV = formato.grupo_05.BonoGastoFijoPDV

    return validar_fuente("BonoGastoFijoPDV",BonoGastoFijoPDV, checklist)

def validar_SIAM(checklist):

    SIAM = formato.grupo_05.SIAM

    return validar_fuente("BonoGastoFijoCoberturaPDV",SIAM, checklist)

