import streamlit as st

from agente_excel import buscar_excels_hoy
from agente_excel import leer_datos_produccion
from agente_excel import guardar_excel_unificado
from agente_ia import generar_proyeccion
from agente_grafico import generar_grafica
from agente_grafico import obtener_estadisticas

from google_drive import subir_archivo_drive

import requests

#micro servicio activo o inactivo 

try:
    respuesta = requests.get("http://127.0.0.1:5000/estado", timeout=2)

    if respuesta.status_code == 200:
        datos_micro = respuesta.json()
        st.success(f"🟢 Microservicio conectado - Estado: {datos_micro['estado']}")
    else:
        st.warning("Microservicio disponible, pero respondió con un estado inesperado.")
except requests.exceptions.RequestException:
    st.warning("🔴 Microservicio no disponible.")
# =========================================
# CONFIGURACIÓN WEB
# =========================================

st.set_page_config(
    page_title="Sistema Ventas y Servicios",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
    <style>
        /* Fondo global ultra oscuro y tipografía moderna */
        .stApp {
            background-color: #0f111a !important;
            color: #e2e8f0 !important;
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }

        /* ALERTAS (Microservicio, Éxito y Errores) CORREGIDAS */
        .stAlert, [data-testid="stNotification"], [data-testid="stNotificationContent"] {
            background-color: #1a202c !important; /* Fondo gris oscuro que resalta */
            border-radius: 10px !important;
            border: 1px solid #334155 !important;
        }
        
        /* Asegurar que los textos dentro de las alertas sean claros y visibles */
        .stAlert p, [data-testid="stNotificationContent"] p, .stAlert div {
            color: #ffffff !important; /* Texto blanco puro obligatorio */
            font-weight: 500 !important;
        }

        /* Contenedores de las métricas (Tarjetas KPI Estilo Oscuro) */
        [data-testid="stMetricValue"] {
            font-size: 1.8rem !important;
            font-weight: 700 !important;
            color: #00ffa3 !important; /* Verde neón para datos */
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.95rem !important;
            color: #94a3b8 !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        [data-testid="stMetric"] {
            background-color: #1e2230 !important;
            padding: 20px !important;
            border-radius: 10px !important;
            border: 1px solid #334155 !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5) !important;
            transition: all 0.2s ease;
        }
        [data-testid="stMetric"]:hover {
            border-color: #00ffa3 !important;
            transform: translateY(-2px);
        }

        /* Botón Principal Inteligente */
        div.stButton > button:first-child {
            background-color: #00cc81 !important; 
            color: #0f111a !important; 
            font-weight: 700 !important;
            font-size: 1.1rem !important;
            padding: 0.6rem 2.5rem !important;
            border-radius: 8px !important;
            border: none !important;
            box-shadow: 0 4px 14px rgba(0, 204, 129, 0.3) !important;
            transition: all 0.3s ease !important;
            width: 100%;
        }
        div.stButton > button:first-child:hover {
            background-color: #00ffa3 !important;
            box-shadow: 0 6px 20px rgba(0, 255, 163, 0.5) !important;
            transform: translateY(-1px);
        }

        /* Títulos y Subtítulos con líneas de separación */
        h1 {
            color: #ffffff !important;
            font-weight: 800 !important;
            text-shadow: 0 2px 4px rgba(0,0,0,0.5);
        }
        h2, h3 {
            color: #f1f5f9 !important;
            font-weight: 600 !important;
            border-bottom: 2px solid #334155 !important;
            padding-bottom: 12px;
            margin-top: 2.5rem !important;
        }

        /* Líneas de las tablas de datos (Dataframe) */
        div[data-testid="stDataFrame"] {
            border: 1px solid #334155 !important;
            border-radius: 8px;
            padding: 5px;
            background-color: #141722 !important;
        }

        /* Bloques de código o texto detectado */
        code {
            background-color: #1e2230 !important;
            color: #38bdf8 !important;
            border: 1px solid #334155 !important;
            border-radius: 6px !important;
            padding: 4px 8px !important;
        }
        
        hr {
            border-top: 1px solid #334155 !important;
        }
    </style>
""", unsafe_allow_html=True)

# =========================================
# TÍTULO
# =========================================

st.title(
    "📊 Sistema Inteligente de Ventas y Servicios"
)

st.write(
    "Análisis automático de archivos Excel"
)


# =========================================
# BOTÓN PRINCIPAL
# =========================================

if st.button("Iniciar Análisis"):

    st.subheader(
        "🤖 Agente Excel"
    )

    archivos_excel = buscar_excels_hoy()

    if not archivos_excel:

        st.error(
            "No se encontraron archivos Excel hoy"
        )

    else:

        st.success(
            f"Archivos encontrados: {len(archivos_excel)}"
        )

        datos = leer_datos_produccion(
            archivos_excel
        )

        if datos.empty:

            st.error(
                "No hay datos disponibles"
            )

        else:

            # ==========================
            # MOSTRAR DATOS
            # ==========================

            st.subheader(
                "📄 Datos encontrados"
            )
            st.dataframe(datos)

            st.write("Columnas detectadas:")
            st.write(datos.columns.tolist())

            print(datos.columns.tolist())

            estadisticas = obtener_estadisticas(datos)          
            # ==========================
            # AGENTE ANALÍTICO
            # ================= =========

            st.subheader(
                "📈 Agente Analítico"
            )

            estadisticas = obtener_estadisticas(
                datos
            )
            st.subheader("🤖 Agente IA")

            respuesta = generar_proyeccion(
            datos,
            estadisticas
            )

            st.write(respuesta)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Servicios Totales",
                estadisticas["Total Servicios"]
            )

            col2.metric(
                "Ventas Totales",
                estadisticas["Total Ventas"]
            )

            col3.metric(
                "Promedio Servicios",
                estadisticas["Promedio Servicios"]
            )

            col4.metric(
                "Promedio Ventas",
                estadisticas["Promedio Ventas"]
            )

            # ==========================
            # GENERAR GRÁFICA
            # ==========================

            ruta_grafica = generar_grafica(
                datos
            )

            if ruta_grafica:

                st.image(
                    ruta_grafica,
                    caption="Reporte de Ventas y Servicios"
                )

                st.success(
                    "Reporte generado correctamente"
                )

                # ======================
                # GOOGLE DRIVE
                # ======================

                resultado = subir_archivo_drive(
                    ruta_grafica
                )

                if resultado:

                    st.success(
                        "Archivo subido a Google Drive"
                    )

                else:

                    st.error(
                        "No se pudo subir a Google Drive"
                    )


# =========================================
# FOOTER
# =========================================

st.markdown("---")

st.write(
    "Sistema Web Inteligente de Producción"
)