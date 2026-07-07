import os
import pandas as pd

from datetime import datetime

# =========================================
# CARPETA DESCARGAS
# =========================================

CARPETA_DESCARGAS = os.path.join(
    os.path.expanduser("~"),
    "Downloads"
)

# =========================================
# BUSCAR EXCEL DEL DÍA
# =========================================

def buscar_excels_hoy():

    archivos_excel = []

    hoy = datetime.now().date()

    for archivo in os.listdir(CARPETA_DESCARGAS):

        if archivo.endswith(".xlsx") or archivo.endswith(".xls"):

            ruta_completa = os.path.join(
                CARPETA_DESCARGAS,
                archivo
            )

            fecha_modificacion = datetime.fromtimestamp(
                os.path.getmtime(ruta_completa)
            ).date()

            if fecha_modificacion == hoy:

                archivos_excel.append(
                    ruta_completa
                )

    return archivos_excel


# =========================================
# LEER DATOS DE PRODUCCIÓN
# =========================================

def leer_datos_produccion(lista_archivos):

    lista_dataframes = []

    for archivo in lista_archivos:

        try:

            df = pd.read_excel(archivo)

            # ============================
            # LIMPIAR NOMBRES DE COLUMNAS
            # ============================

            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
            )

            print("\n===================================")
            print("Archivo leído:")
            print(archivo)
            print("Columnas detectadas:")
            print(df.columns.tolist())
            print("===================================\n")

            lista_dataframes.append(df)

        except Exception as error:

            print(f"Error leyendo: {archivo}")
            print(error)

    if lista_dataframes:

        datos_unificados = pd.concat(
            lista_dataframes,
            ignore_index=True
        )

        return datos_unificados

    return pd.DataFrame()


# =========================================
# GUARDAR EXCEL UNIFICADO
# =========================================

def guardar_excel_unificado(df):

    carpeta_datos = "datos"

    if not os.path.exists(carpeta_datos):

        os.makedirs(carpeta_datos)

    ruta_salida = os.path.join(
        carpeta_datos,
        "reporte_unificado.xlsx"
    )

    df.to_excel(
        ruta_salida,
        index=False
    )

    print(f"Excel unificado guardado en: {ruta_salida}")

    return ruta_salida