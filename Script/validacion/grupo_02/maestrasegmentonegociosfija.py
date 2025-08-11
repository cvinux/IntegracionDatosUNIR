from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_maestrasegmentonegociosfija(checklist):

    maestrasegmentonegociosfija = formato.grupo_02.maestrasegmentonegociosfija

    return validar_fuente("maestrasegmentonegociosfija",maestrasegmentonegociosfija, checklist, extension="txt")
