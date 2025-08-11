from modules.librerias import *
from modules.alertas import *
from modules.agrupacion import *


def validar_BonoGastoFijoEfectividadAltas(checklist):

    BonoGastoFijoEfectividadAltas = formato.grupo_05.BonoGastoFijoEfectividadAltas

    return validar_fuente("BonoGastoFijoEfectividadAltas",BonoGastoFijoEfectividadAltas, checklist)


