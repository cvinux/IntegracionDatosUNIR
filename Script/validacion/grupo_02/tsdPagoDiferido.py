from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_PagoDiferidoFija(checklist):

    PagoDiferidoFija = formato.grupo_02.PagoDiferidoFija

    return validar_fuente("tsdPagoDiferido",PagoDiferidoFija, checklist,extension="csv")

def validar_PagoDiferidoMovil(checklist):

    PagoDiferidoMovil = formato.grupo_02.PagoDiferidoMovil

    return validar_fuente("tsdPagoDiferido",PagoDiferidoMovil, checklist,extension="csv")
