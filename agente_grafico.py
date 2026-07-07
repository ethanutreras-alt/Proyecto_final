import os
import matplotlib.pyplot as plt
import pandas as pd  # Se añade para validar tipos de datos e instancias
from datetime import datetime

# =========================================
# GENERAR GRÁFICA DE BARRAS
# =========================================

def generar_grafica(df):
    # 1. VALIDACIÓN: Verificar si el DataFrame es válido o está vacío
    if df is None or not isinstance(df, pd.DataFrame):
        print("Error: El objeto proporcionado no es un DataFrame de pandas válido.")
        return None
        
    if df.empty:
        print("Error: El DataFrame está vacío. No hay datos para graficar.")
        return None

    columnas_necesarias = [
        "hora",
        "servicios",
        "ventas"
    ]

    for columna in columnas_necesarias:
        if columna not in df.columns:
            print(f"No existe la columna: {columna}")
            return None

    # 2. VALIDACIÓN Y LIMPIEZA: Convertir a numérico y manejar valores nulos (NaN)
    # Copiamos el dataframe para no alterar los datos originales del usuario
    df_limpio = df.copy()
    
    # Aseguramos que servicios y ventas sean numéricos, si hay texto erróneo lo convierte a NaN
    df_limpio["servicios"] = pd.to_numeric(df_limpio["servicios"], errors='coerce')
    df_limpio["ventas"] = pd.to_numeric(df_limpio["ventas"], errors='coerce')
    
    # Rellenamos los valores nulos con 0 para que no rompan la sumatoria (.sum())
    df_limpio["servicios"] = df_limpio["servicios"].fillna(0)
    df_limpio["ventas"] = df_limpio["ventas"].fillna(0)
    
    # Aseguramos que la columna hora no tenga valores nulos (los marcamos como 'N/A')
    df_limpio["hora"] = df_limpio["hora"].fillna("N/A").astype(str)

    # Agrupaciones usando los datos validados y limpios
    servicios_por_hora = df_limpio.groupby(
        "hora"
    )["servicios"].sum()

    ventas_por_hora = df_limpio.groupby(
        "hora"
    )["ventas"].sum()

    # 3. VALIDACIÓN: Verificar si tras la limpieza quedan grupos que graficar
    if servicios_por_hora.empty:
        print("Error: No hay datos válidos por hora para generar la gráfica.")
        return None

    plt.figure(figsize=(12,6))

    posiciones = range(len(servicios_por_hora))

    ancho = 0.4

    plt.bar(
        [p - ancho/2 for p in posiciones],
        servicios_por_hora.values,
        width=ancho,
        label="Servicios"
    )

    plt.bar(
        [p + ancho/2 for p in posiciones],
        ventas_por_hora.values,
        width=ancho,
        label="Ventas"
    )

    plt.xticks(
        posiciones,
        servicios_por_hora.index
    )

    plt.title(
        "Ventas y Servicios por Hora"
    )

    plt.xlabel(
        "Hora"
    )

    plt.ylabel(
        "Cantidad"
    )

    plt.legend()

    plt.grid(True)

    carpeta_reportes = "reportes"

    if not os.path.exists(carpeta_reportes):
        os.makedirs(carpeta_reportes)

    fecha_actual = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    nombre_archivo = (
        f"reporte_{fecha_actual}.png"
    )

    ruta_grafica = os.path.join(
        carpeta_reportes,
        nombre_archivo
    )

    try:
        plt.savefig(ruta_grafica)
    except Exception as e:
        print(f"Error al guardar la imagen de la gráfica: {e}")
        return None
    finally:
        plt.close()

    return ruta_grafica


# =========================================
# ESTADÍSTICAS
# =========================================

def obtener_estadisticas(df):
    # 1. VALIDACIÓN: Verificar si el DataFrame es válido o está vacío antes de calcular
    if df is None or not isinstance(df, pd.DataFrame) or df.empty:
        return {
            "Total Servicios": 0,
            "Total Ventas": 0,
            "Promedio Servicios": 0.0,
            "Promedio Ventas": 0.0
        }

    # Aseguramos la existencia de las columnas para evitar KeyError
    col_servicios = "servicios" if "servicios" in df.columns else None
    col_ventas = "ventas" if "ventas" in df.columns else None

    # 2. VALIDACIÓN: Convertir a numérico ignorando textos corruptos y rellenando nulos con 0
    servicios_numericos = pd.to_numeric(df[col_servicios], errors='coerce').fillna(0) if col_servicios else pd.Series([0])
    ventas_numericas = pd.to_numeric(df[col_ventas], errors='coerce').fillna(0) if col_ventas else pd.Series([0])

    estadisticas = {
        "Total Servicios": int(servicios_numericos.sum()),
        
        "Total Ventas": int(ventas_numericas.sum()),
        
        "Promedio Servicios": round(
            float(servicios_numericos.mean()),
            2
        ),
        
        "Promedio Ventas": round(
            float(ventas_numericas.mean()),
            2
        )
    }

    return estadisticas