from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_BonoGastoFijoPesoB2C(checklist):

    BonoGastoFijoPesoB2C = formato.grupo_01.BonoGastoFijoPesoB2C

    return validar_fuente("BonoGastoFijoPeso",BonoGastoFijoPesoB2C, checklist)

def validar_BonoGastoFijoPesoB2B(checklist):

    BonoGastoFijoPesoB2B = formato.grupo_01.BonoGastoFijoPesoB2B

    return validar_fuente("BonoGastoFijoPeso",BonoGastoFijoPesoB2B, checklist)