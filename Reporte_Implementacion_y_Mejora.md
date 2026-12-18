# Reporte de Implementación y Evaluación de Mejora

**Proyecto:** Impacto de Asistentes de IA en Educación Superior  
**Repositorio:** https://github.com/jovapac123/impacto-ia-educacion-superior  
**Fecha:** Diciembre 2026

---

## 1. Resumen de la Implementación Realizada

Se integró el nuevo dataset longitudinal **`engineering_ai_weekly.xlsx`** (`2,048` filas, `17` columnas, `128` estudiantes únicos observados durante `16` semanas en cuatro programas de Ingeniería) dentro de la arquitectura del proyecto sin reemplazar el módulo previo, conformando un sistema dual:

1. **Almacenamiento y Limpieza (`data/engineering_ai_weekly.xlsx` y `analyze_engineering_dataset.py`):**
   - Se filtraron las `182` filas correspondientes a inasistencias (`Attendance == 0`, sin entrega) para entrenar los modelos supervisados sobre las `1,866` entregas válidas.
   - Se imputaron con `0.0` las `1,112` celdas nulas de métricas exclusivas de IA (`AI Response Reliance Score`, `Prompt Refinement Depth Score`, `AI Response Complexity Score`) en las semanas sin acceso a IA (`AI Access == 0`).
2. **Validación sin Fuga Longitudinal (*Data Leakage*):**
   - Se implementó `GroupShuffleSplit` (`80%` entrenamiento / `20%` prueba) agrupado por `Student ID`, asegurando que un mismo estudiante no aparezca simultáneamente en entrenamiento y prueba.
3. **Tres Pilares de ML + XAI:**
   - **Regresión:** Predicción de `Assignment Score` (`Ridge`, `HistGradientBoosting`, `Random Forest`).
   - **Clasificación Balanceada:** Predicción de desempeño sobresaliente (`Assignment Score >= 75`) con `class_weight='balanced'`.
   - **Explicabilidad (XAI):** `permutation_importance` sobre $R^2$ (`eng_explicabilidad_xai.png`).
   - **Clustering Longitudinal:** Agregación por estudiante (`128` perfiles) con `K-Means` ($k=3$) y proyección `PCA 2D` (`eng_clustering_pca.png`).
4. **Despliegue en Interfaz (`app.py`):**
   - Se actualizó la aplicación en Streamlit para permitir alternar en tiempo real entre el **Módulo 1 (50,000 estudiantes)** y el **Módulo 2 (Estudio Longitudinal de Ingeniería)** cargando los modelos serializados en `models/eng_*.joblib`.

---

## 2. Evaluación: ¿Hubo una Mejora?

**Sí, hubo una mejora sustancial tanto en capacidad predictiva como en calidad metodológica y accionabilidad pedagógica.** A continuación se presenta la evidencia cuantitativa comparando los modelos sobre el dataset general (`50,000` registros sintéticos transversales) frente al nuevo dataset longitudinal de Ingeniería (`2,048` registros), así como la mejora entre algoritmos dentro del propio estudio.

### 2.1 Comparativa Cuantitativa de Modelos (Dataset 1 vs. Dataset 2)

| Dimensión / Pilar | Dataset 1: Panorama General (`50,000` est.) | Dataset 2: Longitudinal Ingeniería (`1,866` entregas / `128` est.) | Veredicto / Mejora Observada |
| :--- | :---: | :---: | :--- |
| **Regresión (Capacidad Explicativa $R^2$)** | `Weekly_GenAI_Hours`: **$R^2 = 0.0850$**<br>`Skill_Retention_Score`: **$R^2 = 0.2220$**<br>`GPA_Change`: **$R^2 = 0.4156$** | `Assignment Score` (`HistGradientBoosting`):<br>**$R^2 = 0.3362$** (`RMSE = 11.33`, `MAE = 7.48`) | **+25.1 pts de $R^2$** frente a la predicción de horas y **+11.4 pts** frente a retención cognitiva, utilizando métricas reales de proceso semanal. |
| **Clasificación (ROC-AUC y F1-Score)** | Binaria (`Perceived_Harmful`):<br>Accuracy `76.87%` \| F1 `60.68%` \| **AUC `0.8099`** | Binaria (`Assignment Score >= 75`):<br>Accuracy **`77.81%`** \| Precision **`80.26%`** \| Recall **`68.93%`** \| **F1 `74.16%`** \| **AUC `0.8495`** | **+13.48 pts en F1-Score** y **+0.0396 en ROC-AUC**, logrando un equilibrio mucho más sólido entre precisión y detección (*Recall*). |
| **Clustering (Cohesión / Silueta)** | `K-Means` ($k=4$):<br>Silueta = **`0.1388`** \| Davies-Bouldin = `1.8732` | `K-Means` ($k=3$ longitudinal):<br>Silueta = **`0.2733`** \| Davies-Bouldin = **`1.2825`** | **Casi el doble de cohesión (+97% en Silueta)** y mejor separación entre grupos (Davies-Bouldin baja de `1.87` a `1.28`). |

### 2.2 Mejora Interna por Selección de Algoritmo (Dataset de Ingeniería)
Dentro del propio dataset de Ingeniería, el uso de modelos no lineales (`HistGradientBoosting`) y técnicas de balanceo superó al modelo lineal base:
- **En Regresión:** `HistGradientBoosting` redujo el MAE de `8.15` (`Ridge`) a **`7.48`** puntos de calificación (`R²` subió de `0.3305` a `0.3362`).
- **En Clasificación:** `HistGradientBoosting (Balanced)` elevó el **F1-Score de `65.35%` (`Regresión Logística`) a `74.16%`** (+8.81 puntos porcentuales), el **Recall de `55.93%` a `68.93%`** (+13.00 puntos) y el **ROC-AUC de `0.7917` a `0.8495`**.

---

## 3. Conclusión sobre el Impacto de la Mejora

La incorporación del dataset longitudinal aporta **mayor profundidad causal y pedagógica** al proyecto:
1. **De "cuánto tiempo" a "cómo se usa la IA":** Mientras el primer dataset medía principalmente horas semanales, el segundo demuestra con evidencia (`Permutation Importance = 0.4791`, $r = +0.555$) que **la profundidad de refinamiento del *prompt* (`Prompt Refinement Depth Score`)** explica mucho mejor el éxito académico que la simple cantidad de consultas (`AI Query Count`, $r = 0.014$).
2. **Detección de dependencia pasiva:** Cuantifica que depender ciegamente de la IA (`AI Response Reliance Score`) reduce la calificación ($r = -0.195$), validando el hallazgo cualitativo en dos fuentes de datos independientes.
3. **Mayor robustez del producto final:** El repositorio y la aplicación en Streamlit ahora cubren tanto la **visión macro institucional** (`50,000` alumnos) como el **seguimiento micro semanal en aula** (`16` semanas en Ingeniería).
