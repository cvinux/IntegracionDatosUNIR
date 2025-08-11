from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_BonoGastoFijoCoberturaACE(checklist):

    BonoGastoFijoCoberturaACE = formato.grupo_06.BonoGastoFijoCoberturaACE

    return validar_fuente("BonoGastoFijoCoberturaACE",BonoGastoFijoCoberturaACE, checklist)
