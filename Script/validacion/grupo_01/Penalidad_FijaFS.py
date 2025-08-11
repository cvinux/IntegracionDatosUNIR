
from modules.librerias import *
from modules.alertas import *
from modules.agrupacion import *


def validar_PenalMigraDown_FSFija(checklist):

    PenalMigraDown_FSFija = formato.grupo_01.PenalMigraDown_FSFija

    return validar_fuente("Penalidad_FijaFS", PenalMigraDown_FSFija, checklist)

def validar_PenalFraud_FSFija(checklist):

    PenalFraud_FSFija = formato.grupo_01.PenalFraud_FSFija

    return validar_fuente("Penalidad_FijaFS",PenalFraud_FSFija, checklist)

def validar_PenalPreventiva_FSFija(checklist):

    PenalPreventiva_FSFija = formato.grupo_01.PenalPreventiva_FSFija

    return validar_fuente("Penalidad_FijaFS",PenalPreventiva_FSFija, checklist)

def validar_PenalBaja_x_Alta_B2B_FSFija(checklist):
    
    PenalBaja_x_Alta_B2B_FSFija = formato.grupo_06.PenalBaja_x_Alta_B2B_FSFija

    return validar_fuente("Penalidad_FijaFS",PenalBaja_x_Alta_B2B_FSFija, checklist)