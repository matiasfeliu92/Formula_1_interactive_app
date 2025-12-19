# 🏎️ Formula 1 Real-Time Data Explorer

Este proyecto es una herramienta de extracción y visualización de datos de la Fórmula 1 en tiempo real. Utiliza la API de OpenF1 para obtener información técnica y deportiva, permitiendo un análisis inmediato de lo que sucede en la pista sin necesidad de almacenamiento intermedio.

---

## 💡 ¿Qué problema resuelve?

El proyecto facilita el acceso y la interpretación de los datos crudos de la F1. Su principal función es:
* **Automatización de Consultas:** Elimina la necesidad de realizar peticiones manuales a múltiples endpoints de la API.
* **Consolidación de Telemetría:** Relaciona datos de sesiones, pilotos y el rendimiento de los monoplazas (velocidad, vueltas, etc.) de forma lógica y estructurada.
* **Análisis Bajo Demanda:** Permite visualizar métricas clave de desempeño en el momento exacto de la ejecución, ideal para análisis rápidos durante o después de un evento.

---

## 🔗 Endpoints de OpenF1 Consultados

El script interactúa con la API base `https://api.openf1.org/v1` accediendo a los siguientes recursos:

| Endpoint | Parámetros Internos | Descripción |
| :--- | :--- | :--- |
| `/sessions` | `date_start`, `date_end` | Filtra las sesiones dentro de un rango de tiempo. |
| `/meetings` | `date_start`, `year` | Obtiene los detalles de los Grandes Premios (reuniones). |
| `/drivers` | `session_key` | Identifica a los pilotos que participaron en la sesión. |
| `/car_data` | `driver_number`, `session_key` | Extrae telemetría (filtrado por velocidades ≥ 290 km/h). |
| `/laps` | `session_key`, `driver_number` | Detalla los tiempos por vuelta de cada piloto. |

---

## 🛠️ Stack Técnico

* **Lenguaje:** Python
* **Manipulación de Datos:** Pandas
* **Interfaz grafica:** Streamlit

---

## 🚀 Instrucciones para Correrlo Localmente

Sigue estos pasos para poner en marcha la aplicación en tu entorno local:

### 1. Clonar el Repositorio
```bash
git clone <tu-repositorio-url>
cd <nombre-del-proyecto>
```

### 2. Crear entorno
python -m venv venv

### 3. Activar entorno
### En Windows:
.\venv\Scripts\activate
### En Linux/macOS:
source venv/bin/activate

### 4. Instalar dependencias
pip install -r requirements.txt

### 5. Iniciar aplicacion
streamlit run main.py