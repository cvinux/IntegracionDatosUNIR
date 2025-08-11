from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_BajasModuladorCazador_Fija(checklist):

    BajasModuladorCazador_Fija = formato.grupo_08.BajasModuladorCazador_Fija

    return validar_fuente("BajasModuladorCazador_Fija",BajasModuladorCazador_Fija, checklist,extension="csv",delimiter='|')
