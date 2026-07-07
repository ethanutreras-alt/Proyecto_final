from google import genai
from pypdf import PdfReader
import pandas as pd
import os


API_KEY = "AQ.Ab8RN6LOtxXfn3Jg8oCzZ4OJK_kto1niBnyIsGacoh6hpaLuzg"


cliente = genai.Client(
    api_key=API_KEY
)


MODELO = "gemini-2.5-flash"

# =====================================
# LEER PDF (Corregido para recibir la variable correctamente)
# =====================================
def leer_pdf(ruta_pdf): # <-- Aquí usamos una variable válida

    if not os.path.exists(ruta_pdf):
        raise FileNotFoundError(
            f"No existe el archivo: {ruta_pdf}"
        )

    texto = ""
    lector = PdfReader(ruta_pdf)

    for pagina in lector.pages:
        contenido = pagina.extract_text()
        if contenido:
            texto += contenido + "\n"

    return texto


# =====================================
# GENERAR PROYECCIÓN
# =====================================
def generar_proyeccion(df, estadisticas):

    try:
        # Obtenemos la ruta exacta de la carpeta de tu proyecto para asegurar que encuentre el PDF
        directorio_actual = os.path.dirname(os.path.abspath(__file__))
        ruta_absoluta_pdf = os.path.join(directorio_actual, "manual_financiero.pdf")

        # Leemos el PDF usando la ruta segura
        documento = leer_pdf(ruta_absoluta_pdf)

        datos = df.to_string(
            index=False
        )

# ============================================================
# PROMPT
# ============================================================
        prompt = f"""

Eres un analista financiero senior especializado en análisis empresarial,
proyección de ventas, inteligencia de negocios (Business Intelligence)
y elaboración de informes ejecutivos.

Tu objetivo es generar un análisis profesional, preciso y basado
exclusivamente en la información proporcionada.

No inventes datos.
Si alguna información no está disponible, indícalo explícitamente y
realiza estimaciones únicamente cuando los datos históricos permitan
inferencias razonables.

==============================
DOCUMENTO FINANCIERO
==============================

{documento}

==============================
ESTADÍSTICAS
==============================

Total Servicios:
{estadisticas["Total Servicios"]}

Total Ventas:
{estadisticas["Total Ventas"]}

Promedio Servicios:
{estadisticas["Promedio Servicios"]}

Promedio Ventas:
{estadisticas["Promedio Ventas"]}

==============================
DATOS HISTÓRICOS
==============================

{datos}

==============================
OBJETIVO
==============================

Realiza un análisis financiero completo utilizando los datos anteriores.

Evalúa:

- Tendencia histórica de ventas.
- Evolución mensual.
- Variación porcentual entre períodos.
- Crecimiento o disminución de ventas.
- Comportamiento de los servicios.
- Relación entre ventas y servicios.
- Rentabilidad estimada.
- Riesgos financieros.
- Oportunidades de crecimiento.
- Indicadores clave (KPI).

Posteriormente genera una proyección de ventas para los próximos meses
utilizando el comportamiento histórico observado.

Las proyecciones deben ser conservadoras, coherentes y justificadas
según los datos disponibles.

==============================
FORMATO DE RESPUESTA
==============================

# RESUMEN EJECUTIVO

Resume en pocos párrafos la situación financiera de la empresa.

# ANÁLISIS DE TENDENCIA

Analiza:

- evolución histórica
- crecimiento mensual
- cambios relevantes
- meses con mejor y peor desempeño
- comportamiento general

# PROYECCIÓN DE VENTAS

Explica el método utilizado para proyectar las ventas.

Incluye la siguiente tabla:

| Mes | Ventas actuales | Ventas proyectadas |
|-----|-----------------|--------------------|

Describe la tendencia esperada para los próximos meses.

# ANÁLISIS FINANCIERO

Relaciona:

- Ventas
- Servicios
- Costos
- Utilidad
- Rentabilidad
- Productividad

Calcula e interpreta los KPI que puedan obtenerse con la información disponible, como por ejemplo:

- Crecimiento porcentual
- Promedio mensual
- Variación mensual
- Tendencia general
- Productividad por servicio
- Ingreso promedio por servicio

Si algún KPI no puede calcularse por falta de datos, indícalo claramente.

# RIESGOS

Identifica los principales riesgos financieros, operativos y comerciales
que puedan afectar las ventas futuras.

# RECOMENDACIONES

Proporciona al menos cinco recomendaciones concretas, prácticas y
priorizadas para mejorar el desempeño financiero y aumentar las ventas.

# CONCLUSIÓN

Presenta una conclusión ejecutiva indicando:

- estado actual del negocio,
- perspectivas futuras,
- nivel de crecimiento esperado,
- sostenibilidad financiera,
- principales acciones recomendadas.

Utiliza lenguaje profesional, claro y estructurado.
Responde siempre en formato Markdown.
"""
    
        # ============================================================


        respuesta = cliente.models.generate_content(
            model=MODELO,
            contents=prompt
        )

        return respuesta.text

    except Exception as e:
        return f"Error generando proyección: {e}"