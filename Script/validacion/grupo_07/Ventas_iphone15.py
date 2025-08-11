from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_Ventas_iphone15(checklist):

    Ventas_iphone15 = formato.grupo_07.Ventas_iphone15

    return validar_fuente("Ventas_iphone15",Ventas_iphone15, checklist)