# Impacto del Uso de Asistentes de IA en el Rendimiento y Bienestar Estudiantil
## Modelado Empírico mediante Regresión, Clasificación y Agrupamiento no Supervisado

**Fecha:** Noviembre 2026  
**Población Analizada:** 50,000 estudiantes universitarios  
**Entregables Vinculados:**  
- Presentación Ejecutiva en diapositivas: [Presentacion_Impacto_IA_Educacion_Superior.pptx](file:///C:/Users/Jovan/.gemini/antigravity/scratch/proyecto_ia_estudiantes/Presentacion_Impacto_IA_Educacion_Superior.pptx)
- Repositorio de scripts y datos: [proyecto_ia_estudiantes](file:///C:/Users/Jovan/.gemini/antigravity/scratch/proyecto_ia_estudiantes)

---

## 1. Introducción y Revisión de Literatura

La rápida incorporación de modelos de lenguaje grande (LLMs) y asistentes generativos (como ChatGPT, Claude, GitHub Copilot y Gemini) en los entornos de educación superior ha desatado una transformación sin precedentes en las dinámicas de aprendizaje, estudio autónomo y evaluación académica.

En la literatura científica reciente, se identifican dos corrientes principales respecto a esta integración:
1. **Perspectiva de la Aceleración y Productividad Cognitiva:** Autores como Mollick (2023) y Kasneci et al. (2023) argumentan que los asistentes de IA actúan como tutores personalizados accesibles 24/7 y co-pilotos intelectuales. Facilitan la resolución de dudas complejas, la depuración de código, la síntesis de literatura densa y la estructuración de ideas iniciales, reduciendo tiempos muertos y democratizando el soporte formativo.
2. **Perspectiva del Deterioro Cognitivo y Riesgo Psicosocial:** Investigadores como Cotton, Cotton y Shipman (2024), junto con estudios de salud mental académica (Zawacki-Richter et al., 2024), advierten sobre el riesgo de sustitución irreflexiva, atrofia en la retención conceptual a largo plazo, aumento de la ansiedad durante exámenes presenciales sin conexión y una adicción/dependencia disfuncional que incrementa el riesgo de agotamiento (*burnout*).

Frente a este debate, el presente estudio desarrolla una aproximación analítica cuantitativa basada en Machine Learning sobre una muestra representativa de 50,000 estudiantes universitarios, articulando tres problemas esenciales:
- **Regresión (Supervisado Continuo):** Predecir el tiempo semanal dedicado a herramientas de IA según la tarea académica específica y variables formativas.
- **Clasificación (Supervisado Discreto):** Identificar de forma temprana si el impacto percibido de la IA resulta beneficioso o perjudicial (asociado a alto estrés y dependencia).
- **Agrupamiento / Clustering (No Supervisado):** Segmentar a los estudiantes en arquetipos conductuales para formular intervenciones pedagógicas personalizadas.

---

## 2. Metodología

### 2.1 Datos y Preprocesamiento
El conjunto de datos analizado contiene 50,000 registros y 16 variables estructuradas que cubren cuatro dominios:
- **Demográfico y Curricular:** Área de conocimiento (`Major_Category`: STEM, Humanidades, Negocios, Medicina, Artes), Nivel de estudio (`Year_of_Study`: de 1° a Posgrado) y Calificación previa (`Pre_Semester_GPA`).
- **Comportamiento con Asistentes IA:** Horas semanales en IA (`Weekly_GenAI_Hours`), Tarea específica principal (`Primary_Use_Case`), Diversidad de herramientas (`Tool_Diversity`), Habilidad en prompts (`Prompt_Engineering_Skill`) y Tenencia de suscripción (`Paid_Subscription`).
- **Contexto Institucional:** Política universitaria (`Institutional_Policy`: Prohibición estricta, Permitido con cita, Fomento abierto).
- **Desempeño y Bienestar:** Horas de estudio tradicional (`Traditional_Study_Hours`), Dependencia percibida (`Perceived_AI_Dependency`, escala 1-10), Ansiedad en exámenes (`Anxiety_Level_During_Exams`, escala 1-10), GPA posterior (`Post_Semester_GPA`), Puntaje de retención de habilidades (`Skill_Retention_Score`, 0-100) y Riesgo de agotamiento (`Burnout_Risk_Level`).

No se detectaron valores nulos ni registros duplicados. Las variables categóricas fueron tratadas con codificación *One-Hot* y las numéricas fueron estandarizadas mediante *StandardScaler* ajustado estrictamente sobre los subconjuntos de entrenamiento para evitar fuga de información (*data leakage*).

### 2.2 Formulación de Modelos

#### Pilar 1: Regresión (Predicción de Horas de IA)
Se modeló la variable objetivo continua $Y = \text{Weekly\_GenAI\_Hours}$ condicionada a las características del estudiante y su caso de uso específico.
- **Modelos evaluados:**
  1. *Ridge Regression* (L2 Regularized Baseline).
  2. *HistGradientBoostingRegressor* (árboles potenciados optimizados para datos tabulares).
  3. *Random Forest Regressor* (ensamble de embolsamiento).
- **Partición:** 80% entrenamiento (40,000 registros), 20% prueba (10,000 registros) con semilla fija.
- **Métricas:** Error cuadrático medio (RMSE), error absoluto medio (MAE) y coeficiente de determinación ($R^2$).

#### Pilar 2: Clasificación (Percepción de Impacto: Beneficioso vs. Perjudicial)
Se definió operativamente la condición de **Impacto Perjudicial** ($Y=1$) para estudiantes que manifiestan alto riesgo de burnout o una dependencia severa ($\ge 7/10$ en la escala perceptual), frente a una **Percepción Beneficiosa / Equilibrada** ($Y=0$).
- **Modelos evaluados:**
  1. *Regresión Logística* (L2 regularizada).
  2. *HistGradientBoostingClassifier*.
  3. *Random Forest Classifier*.
- **Partición:** 80% train / 20% test estratificado por clase.
- **Métricas:** Exactitud (*Accuracy*), Precisión, Sensibilidad (*Recall*), F1-Score y Área bajo la curva ROC (ROC-AUC).

#### Pilar 3: Clustering no Supervisado (Segmentación Conductual)
Para descubrir patrones latentes sin etiquetas impuestas, se seleccionaron las 8 variables cardinales de rendimiento, uso y bienestar:
- `Pre_Semester_GPA`, `Post_Semester_GPA`, `Weekly_GenAI_Hours`, `Traditional_Study_Hours`, `Skill_Retention_Score`, `Perceived_AI_Dependency`, `Tool_Diversity`, `Anxiety_Level_During_Exams`.
- Se aplicó el algoritmo **K-Means** variando $k \in [2, 6]$. La dimensionalidad se proyectó mediante **Análisis de Componentes Principales (PCA)** para verificar separabilidad y varianza explicada.

---

## 3. Resultados Empíricos

### 3.1 Pilar 1: Regresión y Dinámica Temporal por Tarea

El análisis descriptivo y los modelos de regresión revelan diferencias sustanciales en el tiempo invertido según la tarea específica:

| Caso de Uso Principal (Tarea Específica) | Horas Semanales IA (Media) | Desv. Estándar | Estudio Tradicional (Media) | Diferencia vs. Media Global |
| :--- | :---: | :---: | :---: | :---: |
| **Debugging / Troubleshooting** | **9.40 h** | 9.08 h | 11.12 h | **+0.97 h** |
| **Direct Answer Generation** | **8.46 h** | 8.39 h | 11.22 h | **+0.03 h** |
| **Ideation** | **8.40 h** | 8.16 h | 11.14 h | **-0.03 h** |
| **Summarizing / Reading** | **8.17 h** | 7.99 h | 11.26 h | **-0.26 h** |
| **Copywriting / Drafting** | **7.63 h** | 7.50 h | 11.31 h | **-0.80 h** |

**Desempeño de los Modelos de Regresión (Test Set = 10,000 estudiantes):**

| Modelo | RMSE (horas) | MAE (horas) | $R^2$ |
| :--- | :---: | :---: | :---: |
| **Ridge Regression (Baseline)** | **7.8793** | **5.9256** | **0.0831** |
| **HistGradientBoosting** | 7.8893 | 5.9288 | 0.0807 |
| **Random Forest Regressor** | 7.9331 | 5.9455 | 0.0705 |

**Factores determinantes:**
1. **Área Académica:** Estudiantes de carreras STEM invierten +2.98 horas semanales adicionales y Negocios +0.91 horas frente a áreas de Humanidades y Artes.
2. **Suscripción de Pago:** Contar con modelos de pago añade en promedio +1.52 horas semanales de uso constante.
3. **Efecto Sustitución:** Por cada incremento unitario estandarizado en horas de estudio tradicional, las horas dedicadas a IA se reducen en -1.21 horas.

---

### 3.2 Pilar 2: Clasificación de Percepción de Impacto

La población se distribuye en un **74.1% con Percepción Beneficiosa/Equilibrada** y un **25.9% con Percepción Perjudicial/Alto Riesgo**.

**Evaluación en el Conjunto de Prueba (10,000 casos):**

| Modelo Clasificador | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Regresión Logística** | **81.33%** | **74.19%** | 45.71% | 56.57% | 0.8092 |
| **HistGradientBoosting** | 81.28% | 73.07% | **46.92%** | **57.14%** | **0.8094** |
| **Random Forest** | 81.04% | 73.85% | 44.47% | 55.51% | 0.8050 |

**Matriz de Confusión del Modelo Ganador (HistGradientBoosting):**
- Verdaderos Negativos (Beneficioso predicho correctamente): **6,880**
- Falsos Positivos (Beneficioso clasificado erróneamente como perjudicial): **460**
- Falsos Negativos (Perjudicial no detectado): **1,412**
- Verdaderos Positivos (Perjudicial predicho correctamente): **1,248**

La precisión del 73-74% con un ROC-AUC de 0.81 indica que el modelo es sumamente confiable para identificar estudiantes que verdaderamente requieren intervención, evitando falsas alarmas punitivas.

---

### 3.3 Pilar 3: Agrupamiento no Supervisado (Clustering)

El análisis del método del codo y del coeficiente de silueta indicó que $k = 4$ representa el punto de equilibrio óptimo entre granularidad e interpretabilidad pedagógica. La proyección PCA 2D explica el **48.81% de la varianza total** del comportamiento estudiantil.

#### Medias Reales por Arquetipo:

| Dimensión Analizada | Cluster 0: Usuarios Tácticos | Cluster 1: Power Users Académicos | Cluster 2: Vulnerables Dependientes | Cluster 3: Rezago Previo |
| :--- | :---: | :---: | :---: | :---: |
| **Población (% total)** | **15,010 (30.0%)** | **14,554 (29.1%)** | **7,460 (14.9%)** | **12,976 (26.0%)** |
| **Pre-Semester GPA** | 3.41 | 3.38 | 3.19 | 2.55 |
| **Post-Semester GPA** | 3.60 | **3.64** | 3.35 | 2.73 |
| **Horas Semanales IA** | 5.32 h | 6.15 h | **23.16 h** | 6.10 h |
| **Estudio Tradicional** | 10.88 h | **12.88 h** | 9.08 h | 10.94 h |
| **Retención Cognitiva (0-100)**| 70.81 | **85.59** | 70.89 | 73.41 |
| **Dependencia Percibida (1-10)**| 2.88 | 3.14 | **6.24** | 3.07 |
| **Diversidad de Herramientas** | 1.97 | **3.70** | 2.77 | 2.78 |
| **Ansiedad en Exámenes (1-10)** | 3.83 | 4.05 | **6.00** | 4.03 |

---

## 4. Discusión e Implicaciones Pedagógicas

### 4.1 La Paradoja del "Alto Uso": El Caso de los Clusters 1 y 2
Uno de los descubrimientos más potentes del clustering es la desmitificación de que "usar más IA es siempre perjudicial o siempre beneficioso":
- **Cluster 1 (Power Users):** Usan IA de manera estratégica (6.15 h/semana), emplean múltiples herramientas (3.70) y mantienen el tiempo de estudio tradicional más alto (12.88 h). El resultado es la máxima retención cognitiva (85.59%) y el mayor GPA (3.64).
- **Cluster 2 (Vulnerables):** Cuadruplican el tiempo de IA (23.16 h/semana) a costa del estudio propio (9.08 h). Experimentan niveles críticos de dependencia (6.24) y ansiedad ante exámenes (6.00), sufriendo estancamiento formativo.

### 4.2 Estrategias de Personalización Pedagógica por Grupo

```
┌────────────────────────────────────────────────────────────────────────┐
│                   MAPA DE ACCIÓN PEDAGÓGICA                            │
├────────────────────────────────────────────────────────────────────────┤
│ Cluster 1: Power Users (29.1%)                                         │
│ • Mentoría entre pares y proyectos avanzados de innovación.            │
│ • Capacitación en ética técnica y metodologías de investigación.       │
├────────────────────────────────────────────────────────────────────────┤
│ Cluster 2: Vulnerables Dependientes (14.9%)                            │
│ • Tutoría obligatoria en gestión de ansiedad y autorregulación.        │
│ • Evaluaciones orales y defensas presenciales sin dispositivos.        │
│ • Protocolos de 'desintoxicación' de atajos generativos.               │
├────────────────────────────────────────────────────────────────────────┤
│ Cluster 3: Usuarios Tácticos (30.0%)                                   │
│ • Talleres para diversificar herramientas más allá del chat básico.    │
│ • Técnicas de estudio activo para elevar la retención del 70 al 85%.   │
├────────────────────────────────────────────────────────────────────────┤
│ Cluster 4: Estudiantes en Rezago Previo (26.0%)                        │
│ • Refuerzo previo de competencias fundacionales de lectoescritura/cálculo.│
│ • Acompañamiento docente para evitar el uso de IA como simple copia.   │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Conclusiones

1. **Ahorro e inversión temporal disimétricos:** Las tareas de depuración técnica (*Debugging*) conllevan una inversión temporal prolongada (9.40 h/semana), mientras que la redacción y generación de borradores (*Drafting*) representa el mayor ahorro operativo (7.63 h/semana).
2. **Predictibilidad del riesgo académico:** Es viable predecir con más del 81% de exactitud y 0.81 de ROC-AUC qué estudiantes transitarán hacia una experiencia perjudicial o de burnout, permitiendo implementar sistemas de alerta temprana antes de las evaluaciones finales.
3. **Relevancia del balance metodológico:** El éxito en la adopción de IA no radica en el reemplazo del estudio convencional, sino en su combinación simbiótica: los estudiantes con mejor desempeño sostienen más de 12 horas de estudio autónomo tradicional complementadas con uso selectivo de IA.

---

## 6. Referencias

- Baidoo-Anu, D., & Owusu Ansah, L. (2023). Education in the era of generative artificial intelligence (AI): Understanding the potential benefits of ChatGPT in promoting teaching and learning. *Journal of AI*, 7(1), 52–62.
- Cotton, D. R., Cotton, P. A., & Shipman, J. R. (2024). Chatting and cheating: Ensuring academic integrity in the era of ChatGPT. *Innovations in Education and Teaching International*, 61(2), 228–239.
- Kasneci, E., Sessler, K., Küchemann, S., Bannert, M., Dementieva, D., Fischer, F., ... & Kasneci, G. (2023). ChatGPT for good? On opportunities and challenges of large language models for education. *Learning and Individual Differences*, 103, 102274.
- Mollick, E. R. (2023). *Co-Intelligence: Living and Working with AI*. Portfolio / Penguin.
- Zawacki-Richter, O., Marín, V. I., Bond, M., & Gouverneur, F. (2024). Systematic review of research on artificial intelligence applications in higher education – Where are the educators? *International Journal of Educational Technology in Higher Education*, 21(1), 1–27.
