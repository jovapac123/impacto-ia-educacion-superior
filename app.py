import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")

st.set_page_config(
    page_title="IA en Educación Superior - Simulador ML",
    page_icon="🎓",
    layout="wide"
)

@st.cache_resource
def load_models():
    return {
        "reg_hours": joblib.load(os.path.join(MODELS_DIR, "reg_hours_model.joblib")),
        "reg_retention": joblib.load(os.path.join(MODELS_DIR, "reg_retention_model.joblib")),
        "reg_gpa_change": joblib.load(os.path.join(MODELS_DIR, "reg_gpa_change_model.joblib")),
        "clf_harmful": joblib.load(os.path.join(MODELS_DIR, "clf_harmful_model.joblib")),
        "clf_burnout": joblib.load(os.path.join(MODELS_DIR, "clf_burnout_model.joblib")),
        "clustering": joblib.load(os.path.join(MODELS_DIR, "clustering_bundle.joblib")),
    }

st.title("🎓 Impacto de Asistentes de IA en Estudiantes Universitarios")
st.markdown(
    "Simulador interactivo basado en **50,000 registros universitarios** para predecir "
    "el riesgo de impacto perjudicial, retención de habilidades, cambio en el GPA y arquetipo estudiantil."
)

if not os.path.exists(os.path.join(MODELS_DIR, "clf_harmful_model.joblib")):
    st.error("No se encontraron los modelos entrenados en `models/`. Ejecuta primero `python execute_analysis.py`.")
    st.stop()

models = load_models()

# --- Barra Lateral: Perfil del Estudiante ---
st.sidebar.header("Perfil Académico y Hábitos de IA")

major = st.sidebar.selectbox("Área de Estudio", ["STEM", "Business", "Humanities", "Medical", "Arts"])
year = st.sidebar.selectbox("Nivel / Año", ["Freshman", "Sophomore", "Junior", "Senior", "Graduate"])
pre_gpa = st.sidebar.slider("GPA Inicial (Pre-Semestre)", 1.0, 4.0, 3.20, 0.05)

use_case = st.sidebar.selectbox(
    "Caso de Uso Principal de IA",
    ["Debugging/Troubleshooting", "Copywriting/Drafting", "Ideation", "Summarizing_Reading", "Direct_Answer_Generation"]
)
prompt_skill = st.sidebar.selectbox("Habilidad en Prompt Engineering", ["Beginner", "Intermediate", "Advanced"])
policy = st.sidebar.selectbox("Política Institucional", ["Allowed_With_Citation", "Actively_Encouraged", "Strict_Ban"])

tool_div = st.sidebar.slider("Diversidad de Herramientas (1-5)", 1, 5, 3)
paid_sub = st.sidebar.checkbox("¿Tiene suscripción de pago?", value=False)
trad_hours = st.sidebar.slider("Horas Semanales de Estudio Tradicional", 0.0, 35.0, 12.0, 0.5)
genai_hours = st.sidebar.slider("Horas Semanales en Asistentes de IA", 0.0, 40.0, 8.0, 0.5)

st.sidebar.markdown("---")
st.sidebar.subheader("Indicadores para Segmentación (Clustering)")
dep_score = st.sidebar.slider("Dependencia Percibida de IA (1-10)", 1, 10, 3)
anx_score = st.sidebar.slider("Ansiedad en Exámenes (1-10)", 1, 10, 4)

# Construcción de features derivadas
total_effort = genai_hours + trad_hours
ai_ratio = genai_hours / (total_effort + 1e-5)

input_df = pd.DataFrame([{
    "Major_Category": major,
    "Year_of_Study": year,
    "Pre_Semester_GPA": pre_gpa,
    "Primary_Use_Case": use_case,
    "Prompt_Engineering_Skill": prompt_skill,
    "Tool_Diversity": tool_div,
    "Paid_Subscription": paid_sub,
    "Institutional_Policy": policy,
    "Traditional_Study_Hours": trad_hours,
    "Weekly_GenAI_Hours": genai_hours,
    "Total_Effort_Hours": total_effort,
    "AI_Ratio": ai_ratio
}])

# --- Predicciones ---
pred_hours = float(models["reg_hours"].predict(input_df[
    ['Major_Category', 'Year_of_Study', 'Pre_Semester_GPA', 'Primary_Use_Case',
     'Prompt_Engineering_Skill', 'Tool_Diversity', 'Paid_Subscription',
     'Institutional_Policy', 'Traditional_Study_Hours']
])[0])

pred_retention = float(np.clip(models["reg_retention"].predict(input_df)[0], 0, 100))
pred_gpa_change = float(models["reg_gpa_change"].predict(input_df)[0])
pred_post_gpa = float(np.clip(pre_gpa + pred_gpa_change, 0.0, 4.0))

harmful_prob = float(models["clf_harmful"].predict_proba(input_df)[0, 1])
burnout_pred = str(models["clf_burnout"].predict(input_df)[0])

# Clustering
c_bundle = models["clustering"]
c_input = np.array([[
    pre_gpa, pred_post_gpa, genai_hours, trad_hours,
    pred_retention, dep_score, tool_div, anx_score
]])
c_scaled = c_bundle["scaler"].transform(c_input)
cluster_id = int(c_bundle["kmeans"].predict(c_scaled)[0])
cluster_name = c_bundle["name_map"][cluster_id]

# --- Visualización de Resultados ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Riesgo de Impacto Perjudicial", f"{harmful_prob*100:.1f}%",
            "Alerta Alta" if harmful_prob >= 0.5 else "Controlado",
            delta_color="inverse" if harmful_prob >= 0.5 else "normal")
col2.metric("Nivel de Burnout Esperado", burnout_pred)
col3.metric("Retención de Habilidades", f"{pred_retention:.1f} / 100")
col4.metric("GPA Post-Semestre Estimado", f"{pred_post_gpa:.2f}", f"{pred_gpa_change:+.2f}")

st.markdown("---")
c_left, c_right = st.columns([1.2, 1])

with c_left:
    st.subheader("🧩 Arquetipo Estudiantil Asignado")
    st.info(f"**{cluster_name}**")
    st.write(f"- **Proporción de uso de IA (`AI_Ratio`):** {ai_ratio*100:.1f}% del tiempo total de estudio.")
    st.write(f"- **Uso esperado promedio para tu perfil:** {pred_hours:.2f} h/semana en IA (actualmente simulas {genai_hours:.1f} h/semana).")

with c_right:
    st.subheader("💡 Recomendación Pedagógica")
    if harmful_prob >= 0.5 or burnout_pred == "High":
        st.warning(
            "Se detecta riesgo elevado de dependencia o agotamiento. Se recomienda reducir las horas de IA "
            "por debajo de 10 h/semana, reforzar el estudio autónomo tradicional y realizar prácticas sin asistencia digital."
        )
    elif pred_retention >= 80:
        st.success(
            "Equilibrio óptimo entre estudio tradicional y uso estratégico de IA. Mantén la diversidad de herramientas "
            "y el enfoque activo para sostener una alta retención conceptual."
        )
    else:
        st.info(
            "Uso moderado y estable. Para elevar la retención por encima de 80 puntos, combina la IA con técnicas de "
            "autoevaluación y aumenta gradualmente las horas de estudio tradicional."
        )
