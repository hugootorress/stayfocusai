# StayFocusAI
**Sistema de Monitoreo de Productividad mediante Visión Artificial**

StayFocusAI es una herramienta diseñada para maximizar el enfoque del desarrollador. Utiliza **YOLOv8** para detectar distracciones (móviles) en tiempo real y corregir hábitos mediante alertas de voz y notificaciones nativas.


## Características Clave
* **Detección en Tiempo Real:** Basado en YOLOv8n para un alto rendimiento con bajo consumo.
* **Modo Background:** Integración con la bandeja del sistema para no interrumpir el flujo de trabajo.
* **Análisis de Datos:** Generación de reportes visuales (`.png`) basados en logs históricos de productividad.
* **Contenedorizado:** Incluye soporte para Docker para facilitar el despliegue de pruebas.
* **MLOps Ready:** Almacenamiento de `debug_images` para identificar y corregir falsos positivos.

## Stack Tecnológico
* **Core:** Python 3.10+
* **IA/Vision:** Ultralytics YOLOv8, OpenCV
* **Data:** Pandas, Seaborn (Generación de `stats_productividad.csv`)
* **Config:** YAML

## Estructura del Proyecto
```text
├── config.yaml            # Parámetros de configuración
├── Dockerfile             # Configuración de contenedor
├── README.md              # Este archivo
├── requirements.txt       # Dependencias del proyecto
├── data/
│   ├── stats_productividad.csv  # Registro histórico de enfoque
│   └── debug_images/      # Capturas para análisis de falsos positivos
├── models/
│   └── yolov8n.pt         # Pesos del modelo pre-entrenado
└── src/
    ├── analytics.py       # Módulo de generación de estadísticas
    └── main.py            # Punto de entrada de la aplicación
```

## Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd stayfocusai
   ```

2. **Crear entorno virtual:**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual:**
   - En Windows:
     ```bash
     venv\Scripts\activate
     ```
   - En macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ejecutar la aplicación:**
   ```bash
   python src/main.py
   ```

## Configuración

Puedes ajustar los parámetros de la aplicación editando el archivo `config.yaml`. Este archivo permite personalizar:
- ID de la cámara
- Umbrales de detección
- Lógica de alertas
- Rutas de archivos

## Generar Reporte de Productividad

Para generar un reporte visual de tu productividad basado en los datos históricos:
```bash
python src/analytics.py
```
Esto creará un archivo `reporte_productividad.png` con gráficos de frecuencia de distracciones y tiempo perdido.