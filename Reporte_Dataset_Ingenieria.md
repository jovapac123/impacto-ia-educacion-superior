# Reporte de Implementación: Dataset Longitudinal de Ingeniería (`engineering_ai_weekly.xlsx`)

## 1. Descripción y Auditoría del Dataset
- **Dimensiones:** 2,048 registros semanales (128 estudiantes únicos × 16 semanas).
- **Carreras incluidas:** `Systems Engineering`, `Electronic Engineering`, `Processes Engineering`, `Environmental Engineering`.
- **Tipos de actividad:** `Case Study Analysis`, `Engineering Design Report`, `Multi-Step Engineering Problem-Solving`, `Experimental Data Analysis`.
- **Tratamiento de valores faltantes:**
  - `182` filas sin calificación (`Assignment Score`, `Structural Complexity Score`, `Content Richness Score`) corresponden exactamente a inasistencias (`Attendance == 0`), por lo que los modelos supervisados de calificación se entrenaron sobre las **1,866 entregas asistidas**.
  - `1,112` nulos en métricas exclusivas de sesiones con IA (`AI Response Reliance Score`, `Prompt Refinement Depth Score`, `AI Response Complexity Score`) corresponden exactamente a semanas sin acceso a IA (`AI Access == 0`), imputados coherentemente con `0.0`.

## 2. Hallazgos Exploratorios Clave
- **Impacto del Acceso a IA:** Las entregas asistidas por IA promedian **73.90** (`std = 11.69`) frente a **66.52** (`std = 15.17`) sin acceso a IA (**+7.38 puntos**).
- **Calidad sobre Cantidad:** El número de consultas (`AI Query Count`) prácticamente no correlaciona con la nota (`r = 0.014`). En cambio, la calidad de interacción domina:
  - `Prompt Refinement Depth Score`: **$r = +0.555$**
  - `AI Response Complexity Score`: **$r = +0.467$**
  - `AI-Driven Problem-Solving Score`: **$r = +0.380$**
  - `AI Query Efficiency Score`: **$r = +0.377$**
  - `AI Response Reliance Score` (dependencia pasiva): **$r = -0.195$** (correlación negativa).

## 3. Resultados de los Modelos (Validación Agrupada por `Student ID`)
Para evitar fuga de datos longitudinales entre semanas del mismo alumno, la partición `80/20` se realizó mediante `GroupShuffleSplit` agrupado por `Student ID`.

### A. Regresión: Predicción de `Assignment Score`
| Modelo | RMSE | MAE | $R^2$ |
| :--- | :---: | :---: | :---: |
| **HistGradientBoosting** | **11.3284** | **7.4821** | **0.3362** |
| **Ridge Baseline** | 11.3771 | 8.1504 | 0.3305 |
| **Random Forest** | 11.4780 | 8.0171 | 0.3186 |

### B. Clasificación Balanceada: Alto Desempeño (`Assignment Score >= 75`)
| Modelo | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **HistGradientBoosting (Balanced)** | **77.81%** | 80.26% | **68.93%** | **74.16%** | **0.8495** |
| **Random Forest (Balanced)** | 75.72% | **84.43%** | 58.19% | 68.90% | 0.8130 |
| **Regresión Logística (Balanced)** | 72.58% | 78.57% | 55.93% | 65.35% | 0.7917 |

### C. Explicabilidad (XAI — Permutation Importance sobre $R^2$)
1. `Prompt Refinement Depth Score` (`0.4791`)
2. `AI-Driven Problem-Solving Score` (`0.3467`)
3. `Content Richness Score` (`0.2112`)
4. `AI Response Complexity Score` (`0.0627`)
5. `AI Query Count` (`0.0500`)

### D. Clustering Longitudinal (128 Estudiantes, $k=3$, Silueta = `0.2733`)
1. **Dependientes de Respuesta IA (64 alumnos):** Alta consulta (`15.25` queries/sesión), mayor dependencia (`57.07`), menor eficiencia (`2.90`) y promedio `69.25`.
2. **Estrategas de Alto Desempeño (39 alumnos):** Consultas precisas (`8.62`), menor dependencia (`36.66`), máximo refinamiento (`47.70`), máxima eficiencia (`4.67`) y mejor promedio (`72.79`).
3. **Regulares / Asistencia Moderada (25 alumnos):** Asistencia más baja (`79%`), uso moderado de IA (`39%`) y promedio `68.58`.
