from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_TipoCategoriaCazadores(checklist):

    TipoCategoriaCazadores = formato.grupo_08.TipoCategoriaCazadores

    return validar_fuente("TipoCategoriaCazadores",TipoCategoriaCazadores, checklist,extension="csv",delimiter='|')
