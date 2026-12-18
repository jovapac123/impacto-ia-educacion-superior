# Reporte Completo de Cambios del Proyecto (v1.0 → v3.0)

**Repositorio:** https://github.com/jovapac123/impacto-ia-educacion-superior  
**Última actualización:** Diciembre 2026

---

## 1. Línea de Evolución del Proyecto

| Versión | Hito Principal | Alcance y Aportación |
| :--- | :--- | :--- |
| **v1.0** | **Base Analítica Inicial y Presentación** | Modelado base sobre `50,000` registros (`execute_analysis.py`), generación de 5 gráficas, reporte académico (`Reporte_Machine_Learning_IA_Educativa.md`) y presentación ejecutiva en PowerPoint (`Presentacion_Impacto_IA_Educacion_Superior.pptx`). |
| **v2.0** | **Expansión ML, XAI y App Web** | Ingeniería de características (`AI_Ratio`, `Total_Effort_Hours`, `GPA_Change`), Regresión Multi-Target (`Skill_Retention_Score`, `GPA_Change`), Clasificación balanceada (`Recall` subió de `45.7%` a `67.6%`), Clasificación multiclase de *Burnout*, Explicabilidad (`permutation_importance`), Clustering comparativo (`K-Means` vs. `GMM`), serialización en `models/*.joblib` e interfaz web en **Streamlit** (`app.py`). |
| **v3.0** | **Integración de Dataset Longitudinal de Ingeniería** | Incorporación del dataset real de 16 semanas (`engineering_ai_weekly.xlsx`, `2,048` registros / `128` alumnos), pipeline con validación agrupada por estudiante (`GroupShuffleSplit`), nuevo módulo en `app.py`, 5 nuevas gráficas y reportes comparativos de mejora. |

---

## 2. Comparativa Técnica de Cambios (Antes vs. Después)

| Área | Estado Inicial (v1.0) | Estado Actual (v3.0) | Mejora Lograda |
| :--- | :--- | :--- | :--- |
| **Datasets Soportados** | 1 dataset transversal (`50,000` filas). | **2 datasets complementarios**: Transversal (`50,000` filas) + Longitudinal Ingeniería (`2,048` filas / 16 semanas). | Visión macro institucional + seguimiento micro semanal en aula. |
| **Ingeniería de Variables** | 16 columnas originales. | +Variables derivadas (`Total_Effort_Hours`, `AI_Ratio`, `GPA_Change`, `High_Performance`, agregaciones longitudinales por alumno). | Mayor capacidad predictiva y métricas de proceso semanal. |
| **Regresión** | 1 objetivo (`Weekly_GenAI_Hours`, $R^2 = 0.083$). | **4 objetivos**: `Weekly_GenAI_Hours` ($R^2 = 0.085$), `Skill_Retention_Score` ($R^2 = 0.222$), `GPA_Change` ($R^2 = 0.416$) y `Assignment Score` ($R^2 = 0.336$, `MAE = 7.48`). | Predicción directa del impacto académico y calificación semanal. |
| **Clasificación** | Binaria sin balanceo (`Recall = 45.7%`, `AUC = 0.809`). | Binaria balanceada (`Recall = 67.6%`), Multiclase de Burnout (`51.6%` Acc / 3 clases) y Alto Desempeño en Ingeniería (`F1 = 74.16%`, `AUC = 0.8495`). | Detección temprana mucho más sensible y equilibrada. |
| **Explicabilidad (XAI)** | Sin análisis de importancia por permutación. | `permutation_importance` en ambos datasets + gráficas exportadas. | Demuestra que el refinamiento de *prompts* (`0.4791`) supera a la cantidad de consultas (`0.0500`). |
| **Clustering** | `K-Means` ($k=4$, Silueta `0.1388`). | Comparación `K-Means` vs `GMM`, evaluación $k=2..6$ con Silueta y Davies-Bouldin, y Clustering Longitudinal ($k=3$, **Silueta `0.2733`**). | Duplica la cohesión de los arquetipos estudiantiles. |
| **Despliegue / Producto** | Scripts de consola únicamente. | **Aplicación web dual en Streamlit** (`app.py`) conectada a `9` archivos `.joblib` en `models/`. | Simulación interactiva en tiempo real para docentes y alumnos. |

---

## 3. Inventario de Archivos Creados y Modificados

### Scripts y Aplicación
- `execute_analysis.py` *(modificado en v2.0)*: Pipeline completo del dataset de 50,000 estudiantes.
- `analyze_engineering_dataset.py` *(creado en v3.0)*: Pipeline longitudinal del dataset de Ingeniería (`GroupShuffleSplit`, Regresión, Clasificación, XAI y Clustering).
- `app.py` *(creado en v2.0, ampliado en v3.0)*: Simulador web interactivo en Streamlit con selector de módulo (General vs. Ingeniería).
- `create_presentation.py` *(v1.0)*: Generador automático de la presentación `.pptx`.
- `requirements.txt` *(actualizado en v2.0 y v3.0)*: Incluye `scikit-learn`, `pandas`, `matplotlib`, `seaborn`, `python-pptx`, `joblib`, `streamlit` y `openpyxl`.

### Datos, Modelos y Resultados
- `data/engineering_ai_weekly.xlsx` *(creado en v3.0)*: Dataset longitudinal de Ingeniería (2,048 registros).
- `models/` *(creado en v2.0, ampliado en v3.0)*:
  - Módulo General: `reg_hours_model.joblib`, `reg_retention_model.joblib`, `reg_gpa_change_model.joblib`, `clf_harmful_model.joblib`, `clf_burnout_model.joblib`, `clustering_bundle.joblib`.
  - Módulo Ingeniería: `eng_reg_score_model.joblib`, `eng_clf_high_perf_model.joblib`, `eng_clustering_bundle.joblib`.
- `resumen_modelos.json` y `resumen_modelos_ingenieria.json`: Métricas exactas de evaluación de todos los experimentos.
- `graficos/`: `12` visualizaciones a 300 DPI cubriendo EDA, regresión, matrices de confusión, XAI, evaluación de $k$ y proyecciones PCA.

### Documentación y Reportes
- `README.md`: Documentación principal de instalación y uso.
- `Reporte_General.md`: Reporte integral del proyecto (v2.0).
- `Reporte_Dataset_Ingenieria.md`: Análisis y métricas específicas del dataset longitudinal de Ingeniería.
- `Reporte_Implementacion_y_Mejora.md`: Evaluación comparativa de mejora tras implementar el segundo dataset.
- `Guia_Como_Funciona.md`: Arquitectura técnica y guía de ejecución paso a paso.
- `Reporte_de_Cambios.md`: Este registro histórico consolidado de cambios (v1.0 → v3.0).
