from modules.librerias import *
from modules.alertas import *
from modules.estandarizacion import *
from modules.agrupacion import *


def consolidar_BonoGastoFijoEfectividadAltas():

    df = agrupar_BonoGastoFijoEfectividadAltas() 

    if df is not None:
        exportar_csv(df, "BonoGastoFijoEfectividadAltas")

        crear_control_seguimiento(df, "BonoGastoFijoEfectividadAltas")

def agrupar_BonoGastoFijoEfectividadAltas():

    BonoGastoFijoEfectividadAltas = formato.grupo_05.BonoGastoFijoEfectividadAltas

    if not validar_estructura_archivo(BonoGastoFijoEfectividadAltas):
        print("No se agrupo el archivo BonoGastoFijoEfectividadAltas")  
    else:
        df = consolidar_archivo(BonoGastoFijoEfectividadAltas)


        return df