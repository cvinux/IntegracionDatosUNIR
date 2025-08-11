from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_BajasModuladorCazador_Movil(checklist):

    BajasModuladorCazador_Movil = formato.grupo_08.BajasModuladorCazador_Movil

    return validar_fuente("BajasModuladorCazador_Movil",BajasModuladorCazador_Movil, checklist,extension="csv",delimiter='|')
