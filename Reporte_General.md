# Reporte General del Proyecto (v2.0): Impacto del Uso de Asistentes de IA en Educación Superior

**Repositorio:** https://github.com/jovapac123/impacto-ia-educacion-superior  
**Población Analizada:** 50,000 estudiantes universitarios (`ai_student_impact_dataset (1).csv`)  
**Fecha de Actualización:** Diciembre 2026

---

## 1. Introducción y Revisión de Literatura

La adopción acelerada de asistentes de Inteligencia Artificial Generativa (GenAI) en la educación superior ha generado un debate central entre la ganancia de productividad y el riesgo de deterioro cognitivo.
- **Perspectiva de Productividad y Tutoría (Mollick, 2023; Kasneci et al., 2023):** Los modelos de lenguaje operan como tutores personalizados disponibles 24/7, acelerando la depuración de código, la síntesis de lecturas y la estructuración de borradores.
- **Perspectiva de Riesgo Psicosocial y Dependencia (Cotton et al., 2024; Zawacki-Richter et al., 2024):** El uso acrítico puede sustituir el estudio autónomo, erosionar la retención conceptual a largo plazo, elevar la ansiedad ante exámenes presenciales y detonar cuadros de agotamiento (*burnout*).

Este proyecto aborda dicha problemática mediante un ecosistema de Machine Learning compuesto por modelos de **Regresión Multi-Target**, **Clasificación Balanceada (Binaria y Multiclase)**, **Explicabilidad (XAI)**, **Agrupamiento No Supervisado (Clustering)** y una **aplicación interactiva de simulación en Streamlit**.

---

## 2. Metodología

### 2.1 Ingeniería de Características (*Feature Engineering*)
A partir de las 16 variables originales, se construyeron 3 variables derivadas de alto valor explicativo:
- `Total_Effort_Hours = Weekly_GenAI_Hours + Traditional_Study_Hours` (esfuerzo académico semanal total).
- `AI_Ratio = Weekly_GenAI_Hours / (Total_Effort_Hours + 1e-5)` (proporción del tiempo de estudio delegada a IA).
- `GPA_Change = Post_Semester_GPA - Pre_Semester_GPA` (variación neta del rendimiento académico al cierre del semestre, utilizada exclusivamente como variable objetivo para evitar fuga de datos).

### 2.2 Arquitectura de Modelado
1. **Preprocesamiento estricto:** Partición `80%` entrenamiento / `20%` prueba antes de ajustar `StandardScaler` (numéricas) y `OneHotEncoder(drop='first')` (categóricas) dentro de `Pipeline` + `ColumnTransformer`.
2. **Pilar 1 — Regresión Multi-Target:**
   - **1A (`Weekly_GenAI_Hours`):** `Ridge`, `HistGradientBoostingRegressor` (ajustado con `RandomizedSearchCV` 3-fold) y `RandomForestRegressor`.
   - **1B (`Skill_Retention_Score` y `GPA_Change`):** Evaluación comparativa entre `Ridge` y `HistGradientBoostingRegressor`.
3. **Pilar 2 — Clasificación Balanceada:**
   - **2A (Binaria — `Perceived_Harmful`):** Definida como `1` cuando `Burnout_Risk_Level == 'High'` o `Perceived_AI_Dependency >= 7` (25.9% de la población). Se aplicó `class_weight='balanced'` en `LogisticRegression`, `HistGradientBoostingClassifier` y `RandomForestClassifier`, validado con `StratifiedKFold` (3-fold CV AUC).
   - **2B (Multiclase — `Burnout_Risk_Level`):** Predicción directa de las 3 categorías (`Low`, `Medium`, `High`) con `HistGradientBoostingClassifier(class_weight='balanced')`.
4. **Explicabilidad (XAI):** Cálculo de importancia por permutación (`permutation_importance`, 5 repeticiones sobre conjunto de prueba) midiendo la caída en `F1-Score`.
5. **Pilar 3 — Clustering No Supervisado:** Evaluación de `K-Means` ($k \in [2, 6]$) y comparación contra `GaussianMixture` (GMM) mediante **Silhouette Score** y **Davies-Bouldin Index**, con proyección `PCA` 2D.

---

## 3. Resultados Consolidados

### 3.1 Pilar 1: Regresión
- **Predicción de Horas Semanales en IA (`Weekly_GenAI_Hours`):**
  - `HistGradientBoosting (Tuned)`: **RMSE = 7.8709 h** | **MAE = 5.9153 h** | **$R^2$ = 0.0850**
  - `Ridge Baseline`: RMSE = 7.8793 h | MAE = 5.9256 h | $R^2$ = 0.0831
  - `Random Forest`: RMSE = 7.9328 h | MAE = 5.9458 h | $R^2$ = 0.0705
- **Predicción de Impacto Académico Real (Multi-Target):**
  - `Skill_Retention_Score` (`HistGradientBoosting`): **RMSE = 11.7110** | **MAE = 9.4724** | **$R^2$ = 0.2220** (supera a Ridge $R^2 = 0.1820$).
  - `GPA_Change` (`HistGradientBoosting`): **RMSE = 0.1417** | **MAE = 0.1115** | **$R^2$ = 0.4156** (supera ampliamente a Ridge $R^2 = 0.2797$).

### 3.2 Pilar 2: Clasificación Balanceada y Multiclase
- **Clasificación Binaria (`Perceived_Harmful`):**
  - `Regresión Logística (Balanced)`: **Accuracy = 76.69%** | Precision = 55.03% | **Recall = 67.63%** | **F1 = 60.68%** | Test AUC = 0.8096 (CV AUC = 0.8180).
  - `HistGradientBoosting (Balanced)`: Accuracy = 76.87% | Precision = 55.51% | Recall = 65.75% | F1 = 60.20% | **Test AUC = 0.8099**.
  - `Random Forest (Balanced)`: **Accuracy = 78.07%** | Precision = 58.10% | Recall = 62.97% | F1 = 60.44% | Test AUC = 0.8061.
- **Clasificación Multiclase (`Burnout_Risk_Level`):**
  - `HistGradientBoosting (Balanced)`: **Accuracy = 51.61%** | **F1-Macro = 52.08%**.

### 3.3 Explicabilidad (Permutation Importance sobre F1-Score)
Las variables con mayor impacto en la detección de riesgo perjudicial fueron:
1. `Weekly_GenAI_Hours` (`0.1382`)
2. `Total_Effort_Hours` (`0.0561`)
3. `Traditional_Study_Hours` (`0.0406`)
4. `Year_of_Study` (`0.0230`)
5. `Pre_Semester_GPA` (`0.0069`)
6. `Institutional_Policy` (`0.0031`)

### 3.4 Pilar 3: Clustering (K-Means vs. GMM)
- **Evaluación de $k$ en K-Means:**
  - $k=2$: Silueta = `0.1677` | Davies-Bouldin = `2.1021`
  - $k=3$: Silueta = `0.1730` | Davies-Bouldin = `1.7689`
  - **$k=4$ (seleccionado por interpretabilidad pedagógica):** Silueta = `0.1388` | Davies-Bouldin = `1.8732`
  - $k=5$: Silueta = `0.1262` | Davies-Bouldin = `1.8399`
  - $k=6$: Silueta = `0.1198` | Davies-Bouldin = `1.8023`
- **Comparación con GMM ($k=4$):** Silueta = `0.0481` | Davies-Bouldin = `2.7317`. K-Means supera claramente a GMM en cohesión y separabilidad.
- **Proyección PCA 2D:** Explica el **48.81%** de la varianza total (25.38% PC1 + 23.43% PC2).

---

## 4. Discusión y Conclusiones
1. **El balanceo de clases es esencial para alertas tempranas:** Sin `class_weight='balanced'`, el modelo solo detectaba el 45.7%–46.9% de los estudiantes en riesgo; con el balanceo, el **Recall subió a 67.63%**, permitiendo intervenir oportunamente sobre más de dos tercios de la población vulnerable.
2. **Impacto real medible:** `HistGradientBoosting` logra explicar el **41.56% de la varianza del cambio neto de GPA** (`GPA_Change`), demostrando que los hábitos de uso de IA y estudio tradicional tienen un efecto no lineal directo sobre el rendimiento.
3. **Estrategia pedagógica:** Las universidades deben sustituir las prohibiciones absolutas por políticas de citación transparente, mentoría diferenciada según los 4 arquetipos del clustering y simuladores preventivos como el implementado en `app.py`.

---

## 5. Referencias
- Baidoo-Anu, D., & Owusu Ansah, L. (2023). Education in the era of generative artificial intelligence (AI). *Journal of AI*, 7(1), 52–62.
- Cotton, D. R., Cotton, P. A., & Shipman, J. R. (2024). Chatting and cheating: Ensuring academic integrity in the era of ChatGPT. *Innovations in Education and Teaching International*, 61(2), 228–239.
- Kasneci, E., et al. (2023). ChatGPT for good? On opportunities and challenges of large language models for education. *Learning and Individual Differences*, 103, 102274.
- Mollick, E. R. (2023). *Co-Intelligence: Living and Working with AI*. Portfolio / Penguin.
- Zawacki-Richter, O., et al. (2024). Systematic review of research on artificial intelligence applications in higher education. *International Journal of Educational Technology in Higher Education*, 21(1), 1–27.
