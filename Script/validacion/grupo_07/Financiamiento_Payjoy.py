from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *


def validar_Financiamiento_Payjoy(checklist):

    Financiamiento_Payjoy = formato.grupo_07.Financiamiento_Payjoy

    return validar_fuente("Financiamiento_Payjoy",Financiamiento_Payjoy, checklist)