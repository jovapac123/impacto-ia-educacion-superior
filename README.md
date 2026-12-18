# Impacto del Uso de Asistentes de IA en la Educación Superior (v2.0)

Proyecto integral de Ciencia de Datos y Machine Learning sobre una muestra de **50,000 estudiantes universitarios** para analizar, predecir y simular el impacto académico, temporal y psicosocial del uso de asistentes de IA generativa.

## Estructura del Proyecto

- `execute_analysis.py`: Pipeline v2.0 con ingeniería de características (`AI_Ratio`, `Total_Effort_Hours`, `GPA_Change`), modelos multi-target de Regresión y Clasificación balanceada, explicabilidad (XAI por permutación), clustering comparativo (K-Means vs. GMM) y serialización de modelos.
- `app.py`: Aplicación web interactiva en **Streamlit** para simular el perfil de un estudiante en tiempo real.
- `create_presentation.py`: Generación automatizada de la presentación ejecutiva en PowerPoint (`Presentacion_Impacto_IA_Educacion_Superior.pptx`).
- `models/`: Modelos y preprocesadores entrenados exportados con `joblib`.
- `resumen_modelos.json`: Métricas consolidadas de desempeño de todos los modelos evaluados.
- `graficos/`: Visualizaciones exportadas a 300 DPI (incluyendo XAI y evaluación de $k$).
- **Documentación y Reportes:**
  - `Reporte_General.md`: Reporte integral de investigación, metodología, resultados y conclusiones.
  - `Reporte_de_Cambios.md`: Registro técnico de mejoras implementadas entre la versión v1.0 y v2.0.
  - `Guia_Como_Funciona.md`: Guía técnica de arquitectura, flujo de datos y ejecución paso a paso.

## Instalación y Uso

```bash
pip install -r requirements.txt
python execute_analysis.py
streamlit run app.py
```
