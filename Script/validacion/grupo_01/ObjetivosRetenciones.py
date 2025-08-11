from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_ObjetivosRetenciones(checklist):

    ObjetivosRetenciones_Movil = formato.grupo_01.ObjetivosRetenciones_Movil

    return validar_fuente("ObjetivosRetenciones",ObjetivosRetenciones_Movil, checklist)
