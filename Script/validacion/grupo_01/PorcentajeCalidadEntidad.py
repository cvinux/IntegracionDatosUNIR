from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_PorcentajeCalidadEntidad(checklist):

    PorcentajeCalidadEntidad = formato.grupo_01.PorcentajeCalidadEntidad

    return validar_fuente("PorcentajeCalidadEntidad",PorcentajeCalidadEntidad, checklist)
