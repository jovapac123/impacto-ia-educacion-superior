# Guía Técnica: ¿Cómo Funciona el Sistema?

Esta guía explica paso a paso la arquitectura del proyecto, cómo fluyen los datos desde el archivo CSV hasta la aplicación web, y cómo ejecutar o modificar cada componente.

---

## 1. Arquitectura y Flujo de Datos

```
[Dataset CSV (50,000 filas)]
         │
         ▼
[execute_analysis.py]
  ├── 1. Ingeniería de Características (AI_Ratio, Total_Effort_Hours, GPA_Change)
  ├── 2. Preprocesamiento (ColumnTransformer: StandardScaler + OneHotEncoder)
  ├── 3. Entrenamiento y Evaluación:
  │      ├── Regresión (Horas IA, Retención de Habilidades, Cambio GPA)
  │      ├── Clasificación Balanceada (Riesgo Perjudicial + Burnout Multiclase)
  │      ├── Explicabilidad XAI (Permutation Importance)
  │      └── Clustering (K-Means vs GMM + PCA 2D)
  ├── 4. Exportación de Gráficas (graficos/*.png) y Métricas (resumen_modelos.json)
  └── 5. Serialización de Modelos (models/*.joblib)
         │
         ▼
[app.py (Streamlit)] ──► Carga models/*.joblib y predice en tiempo real para un estudiante
```

---

## 2. Explicación de Cada Componente

### A. `execute_analysis.py` (Entrenamiento y Análisis)
Es el motor principal de ciencia de datos:
1. **Carga y Limpieza:** Lee `ai_student_impact_dataset (1).csv` y genera tres columnas calculadas:
   - `Total_Effort_Hours`: Suma de horas de IA y estudio tradicional.
   - `AI_Ratio`: Qué fracción del tiempo total de estudio corresponde a IA.
   - `GPA_Change`: Diferencia entre el GPA final y el inicial.
2. **Prevención de Fuga de Datos (*Data Leakage*):** Antes de escalar o codificar variables, divide los datos en 80% entrenamiento y 20% prueba (`train_test_split`). Cada `Pipeline` encapsula su `ColumnTransformer` para que los parámetros de escalado se aprendan únicamente del entrenamiento.
3. **Modelos Guardados en `models/`:**
   - `reg_hours_model.joblib`: Predice cuántas horas semanales de IA suele usar un perfil similar.
   - `reg_retention_model.joblib`: Estima el puntaje de retención conceptual (0–100).
   - `reg_gpa_change_model.joblib`: Estima cuánto subirá o bajará el GPA al final del semestre.
   - `clf_harmful_model.joblib`: Calcula la probabilidad (0%–100%) de que el uso de IA sea perjudicial (alto burnout o dependencia $\ge 7$).
   - `clf_burnout_model.joblib`: Clasifica el nivel esperado de agotamiento (`Low`, `Medium`, `High`).
   - `clustering_bundle.joblib`: Contiene el `StandardScaler`, el modelo `KMeans` ($k=4$) y el diccionario de nombres de los 4 arquetipos estudiantiles.

### B. `app.py` (Simulador Interactivo en Streamlit)
Es la interfaz pensada para docentes, tutores o estudiantes:
1. **Barra lateral:** Permite ajustar área académica, año, GPA previo, caso de uso principal, habilidad en *prompting*, política universitaria, horas semanales de estudio tradicional, horas de IA, dependencia y ansiedad.
2. **Cálculo automático:** Al mover cualquier control, `app.py` calcula `Total_Effort_Hours` y `AI_Ratio`, consulta los 6 modelos en memoria (cacheados con `@st.cache_resource` para respuesta instantánea) y muestra:
   - **4 KPIs principales:** Probabilidad de Riesgo Perjudicial, Nivel de Burnout esperado, Retención estimada y GPA Post-Semestre estimado.
   - **Arquetipo Estudiantil:** Indica a cuál de los 4 clusters pertenece el perfil simulado.
   - **Recomendación Pedagógica:** Genera un consejo práctico adaptado al nivel de riesgo y retención.

### C. `create_presentation.py` (Generador de PowerPoint)
Lee `resumen_modelos.json` y las imágenes de `graficos/` para construir automáticamente la presentación ejecutiva de 12 diapositivas (`Presentacion_Impacto_IA_Educacion_Superior.pptx`).

---

## 3. Cómo Ejecutar el Proyecto Paso a Paso

### 1. Clonar el repositorio e instalar dependencias
```bash
git clone https://github.com/jovapac123/impacto-ia-educacion-superior.git
cd impacto-ia-educacion-superior
pip install -r requirements.txt
```

### 2. Re-entrenar los modelos (opcional, ya vienen guardados en `models/`)
Si modificas el dataset o agregas nuevas variables, ejecuta:
```bash
python execute_analysis.py
```
Esto actualizará los archivos `.joblib` en `models/`, las gráficas en `graficos/` y las métricas en `resumen_modelos.json`.

### 3. Lanzar la aplicación web interactiva
```bash
streamlit run app.py
```
Se abrirá automáticamente en tu navegador (por defecto en `http://localhost:8501`) lista para realizar simulaciones en tiempo real.
