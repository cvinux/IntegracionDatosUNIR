from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_BonoGestionneg(checklist):

    BonoGestionneg = formato.grupo_01.BonoGestionneg

    return validar_fuente("MaestraCuotaNegociosTSD",BonoGestionneg, checklist)

def validar_fijaingre(checklist):

    fijaingre = formato.grupo_01.fijaingre

    return validar_fuente("MaestraCuotaNegociosTSD",fijaingre, checklist)
