from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_MaestraCarteraNegociosMovilCAEQ(checklist):

    Cartera_Caeq = formato.grupo_02.Cartera_Caeq

    return validar_fuente("MaestraCarteraNegociosMovilCAEQ",Cartera_Caeq, checklist, extension="txt")
