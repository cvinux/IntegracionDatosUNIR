from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_auxCoberturaNodosCobranzas(checklist):

    auxCoberturaNodosCobranzas = formato.grupo_06.CoberturaNodosCobranza

    return validar_fuente("auxCoberturaNodosCobranzas",auxCoberturaNodosCobranzas, checklist)
