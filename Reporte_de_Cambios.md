# Reporte de Cambios y Mejoras (v1.0 → v2.0)

Este documento detalla todas las mejoras implementadas sobre el proyecto original para resolver las limitaciones detectadas en la versión inicial y habilitar su despliegue interactivo.

---

## 1. Resumen Comparativo (Antes vs. Después)

| Área | Versión v1.0 (Inicial) | Versión v2.0 (Actual) | Impacto / Mejora |
| :--- | :--- | :--- | :--- |
| **Variables (*Features*)** | 16 columnas crudas sin transformaciones derivadas. | +3 variables nuevas (`Total_Effort_Hours`, `AI_Ratio`, `GPA_Change`). | Captura la proporción de delegación a IA y el cambio neto de GPA. |
| **Regresión** | 1 solo objetivo (`Weekly_GenAI_Hours`), sin ajuste de hiperparámetros. | **3 objetivos**: `Weekly_GenAI_Hours` (con `RandomizedSearchCV`), `Skill_Retention_Score` y `GPA_Change`. | Se alcanza **$R^2 = 0.4156$** en `GPA_Change` y **$R^2 = 0.2220$** en retención. |
| **Clasificación Binaria** | Sin balanceo de clases (Recall = 45.7%–46.9%, F1 = 56.6%–57.1%). | `class_weight='balanced'` + validación cruzada 3-fold CV AUC. | **Recall sube a 67.63%** (+21.9 pts) y **F1 sube a 60.68%**. |
| **Clasificación Multiclase** | No existía. | Predicción de `Burnout_Risk_Level` (`Low`, `Medium`, `High`). | Accuracy = 51.61%, F1-Macro = 52.08% en 3 clases balanceadas. |
| **Explicabilidad (XAI)** | Caja negra (sin análisis de importancia de variables en clasificación). | `permutation_importance` + gráfica `explicabilidad_importancia_variables.png`. | Identifica `Weekly_GenAI_Hours` y `Total_Effort_Hours` como factores clave. |
| **Clustering** | Solo `K-Means` con $k=4$ fijo, sin métricas formales guardadas. | Evaluación $k=2..6$ (Silueta + Davies-Bouldin) y comparación contra `GMM`. | Demuestra que `K-Means` supera a `GMM` (Silueta 0.1388 vs. 0.0481) y genera `clustering_evaluacion_k.png`. |
| **Despliegue / Producto** | Solo scripts batch de consola. | Serialización en `models/*.joblib` + app web en **Streamlit** (`app.py`). | Cualquier docente o estudiante puede simular casos en tiempo real. |

---

## 2. Detalle Técnico de Archivos Modificados y Creados

### Modificados
- **`execute_analysis.py`:** Refactorizado completamente para incluir ingeniería de características, tuning con `RandomizedSearchCV`, 3 objetivos de regresión, clasificación binaria balanceada + multiclase de burnout, `permutation_importance`, comparación `KMeans` vs. `GaussianMixture`, exportación de 6 modelos `.joblib` y nuevas gráficas.
- **`requirements.txt`:** Añadidas las dependencias `joblib>=1.3.0` y `streamlit>=1.30.0`.
- **`README.md`:** Actualizado con la estructura v2.0 y comandos para lanzar la aplicación web.
- **`resumen_modelos.json`:** Ampliado con métricas de `multi_reg_results`, `burnout_multiclass`, `xai_top_features`, `clustering_k_eval` y `gmm_k4_eval`.

### Creados
- **`app.py`:** Interfaz web interactiva en Streamlit conectada a los 6 modelos serializados en `models/`.
- **`models/`:**
  - `reg_hours_model.joblib`
  - `reg_retention_model.joblib`
  - `reg_gpa_change_model.joblib`
  - `clf_harmful_model.joblib`
  - `clf_burnout_model.joblib`
  - `clustering_bundle.joblib`
- **`graficos/explicabilidad_importancia_variables.png`** y **`graficos/clustering_evaluacion_k.png`**.
- **Documentación:** `Reporte_General.md`, `Reporte_de_Cambios.md` y `Guia_Como_Funciona.md`.
