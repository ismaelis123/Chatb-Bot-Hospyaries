from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import os

app = Flask(__name__)
CORS(app)

# ==================== DOCUMENTO HOSPYARIES ====================
documento = """
HOSPYARIES: SISTEMA DE GESTIÓN HOTELERA

DESCRIPCIÓN GENERAL DEL PROYECTO
HospyAries es una aplicación móvil híbrida tipo PWA desarrollada para el Hotel 2 Aries, con el objetivo de digitalizar la gestión de reservaciones, el control de habitaciones y el registro de clientes. El sistema reemplaza el uso de cuadernos físicos por una plataforma digital moderna, permitiendo una mejor organización, acceso rápido a la información y una administración más eficiente del hotel.

PROBLEMA IDENTIFICADO
El hotel actualmente utiliza un sistema manual basado en cuadernos, lo que genera errores, pérdida de información, dificultad para consultar la disponibilidad de habitaciones y repetición de datos de clientes. Además, el control de ventas por turno carece de precisión y organización.

SOLUCIÓN PROPUESTA
HospyAries propone una solución digital basada en tecnologías como React y Supabase, permitiendo registrar clientes, gestionar reservaciones, visualizar habitaciones disponibles y generar reportes en tiempo real mediante indicadores clave (KPIs).

FUNCIONALIDADES PRINCIPALES
- Registro y gestión de clientes
- Sistema de reservaciones
- Visualización del estado de habitaciones
- Catálogo de habitaciones con precios
- Control de ventas por turno
- Generación de reportes
- Panel administrativo
- Visualización de datos mediante KPIs

INDICADORES CLAVE DE RENDIMIENTO (KPIs)

KPI 1: Ingresos por turno (día y noche). Permite identificar cuál turno es más rentable y optimizar la organización del personal.

KPI 2: Nivel de ocupación de habitaciones. Muestra cuántas están ocupadas en relación con el total disponible.

KPI 3: Cantidad de reservaciones en el tiempo. Permite identificar temporadas de alta y baja demanda.

KPI 4: Ingresos diarios. Permite identificar los días más rentables del hotel.

KPI 5: Frecuencia de clientes. Permite identificar clientes recurrentes y mejorar la fidelización.

CONCLUSIÓN
El desarrollo de HospyAries permitirá modernizar la gestión del Hotel 2 Aries, optimizando sus procesos administrativos, mejorando la atención al cliente y facilitando la toma de decisiones mediante el uso de datos y KPIs. Esto contribuirá a aumentar la eficiencia operativa y la competitividad del negocio.
"""

secciones = re.split(r'\n\n(?=[A-ZÁÉÍÓÚÑ])', documento.strip())

def buscar_respuesta(pregunta):
    pregunta = pregunta.lower()
    mejores = []
    for seccion in secciones:
        if not seccion.strip(): continue
        coincidencias = sum(1 for palabra in pregunta.split() if palabra in seccion.lower())
        if coincidencias > 0:
            mejores.append((coincidencias, seccion.strip()))
    if mejores:
        mejores.sort(reverse=True, key=lambda x: x[0])
        return mejores[0][1]
    return None

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    mensaje = data.get('message', '').strip()
    
    if not mensaje:
        return jsonify({'reply': 'Por favor escribe una pregunta.'})
    
    respuesta = buscar_respuesta(mensaje)
    if respuesta:
        return jsonify({'reply': respuesta})
    else:
        return jsonify({'reply': 'Lo siento, no tengo información sobre esa pregunta en el documento de HospyAries.'})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)