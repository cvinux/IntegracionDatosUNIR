from modules.librerias import *
from modules.alertas import *
from modules.agrupacion import *


def validar_BonoGastoFijoCobertura(checklist):

    BonoGastoFijoCobertura = formato.grupo_01.BonoGastoFijoCobertura

    return validar_fuente("BonoGastoFijoCobertura",BonoGastoFijoCobertura, checklist)

