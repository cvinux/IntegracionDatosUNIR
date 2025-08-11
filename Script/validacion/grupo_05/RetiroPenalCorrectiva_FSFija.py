
from modules.librerias import *
from modules.alertas import *

from modules.agrupacion import *

def validar_RetiroPenalCorrectiva_FSFija(checklist):

    RetiroPenalCorrectiva_FSFija = formato.grupo_05.RetiroPenalCorrectiva_FSFija

    return validar_fuente("RetiroPenalCorrectiva_FSFija",RetiroPenalCorrectiva_FSFija, checklist)

