# Impacto del Uso de Asistentes de IA en la Educación Superior

Proyecto integral de Ciencia de Datos y Machine Learning sobre una muestra de **50,000 estudiantes universitarios** para analizar el impacto académico, temporal y psicosocial del uso de asistentes de IA generativa.

## Estructura del Proyecto

- `execute_analysis.py`: Pipeline completo de preprocesamiento, entrenamiento y evaluación de modelos de Regresión, Clasificación y Clustering, además de generación de gráficos en `graficos/`.
- `create_presentation.py`: Generación automatizada de la presentación ejecutiva en PowerPoint (`Presentacion_Impacto_IA_Educacion_Superior.pptx`).
- `resumen_modelos.json`: Métricas consolidadas de desempeño de todos los modelos evaluados.
- `Reporte_Machine_Learning_IA_Educativa.md`: Reporte técnico con introducción, revisión de literatura, metodología, resultados, discusión y referencias.
- `graficos/`: Visualizaciones exportadas a 300 DPI.

## Pilares de Modelado Implementados

1. **Regresión (Predicción Continua):** Estimación de horas semanales invertidas en IA (`Weekly_GenAI_Hours`) según tarea específica, carrera, suscripción y estudio tradicional (Ridge, HistGradientBoosting, Random Forest).
2. **Clasificación (Detección de Riesgo / Percepción):** Predicción de impacto beneficioso vs. perjudicial (alto burnout o dependencia severa $\ge 7/10$) con métricas superiores al 81% de Accuracy y 0.809 de ROC-AUC.
3. **Agrupamiento / Clustering (No Supervisado):** Segmentación mediante K-Means ($k=4$) y proyección PCA 2D en cuatro arquetipos estudiantiles para personalizar estrategias pedagógicas.

## Instalación y Uso

```bash
pip install -r requirements.txt
python execute_analysis.py
python create_presentation.py
```
