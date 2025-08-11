from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_BonoGastoFijoCoberturaPDV(checklist):

    BonoGastoFijoCoberturaPDV = formato.grupo_05.BonoGastoFijoCoberturaPDV

    return validar_fuente("BonoGastoFijoCoberturaPDV",BonoGastoFijoCoberturaPDV, checklist)


