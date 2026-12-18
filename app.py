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
def load_general_models():
    return {
        "reg_hours": joblib.load(os.path.join(MODELS_DIR, "reg_hours_model.joblib")),
        "reg_retention": joblib.load(os.path.join(MODELS_DIR, "reg_retention_model.joblib")),
        "reg_gpa_change": joblib.load(os.path.join(MODELS_DIR, "reg_gpa_change_model.joblib")),
        "clf_harmful": joblib.load(os.path.join(MODELS_DIR, "clf_harmful_model.joblib")),
        "clf_burnout": joblib.load(os.path.join(MODELS_DIR, "clf_burnout_model.joblib")),
        "clustering": joblib.load(os.path.join(MODELS_DIR, "clustering_bundle.joblib")),
    }

@st.cache_resource
def load_engineering_models():
    return {
        "reg_score": joblib.load(os.path.join(MODELS_DIR, "eng_reg_score_model.joblib")),
        "clf_high_perf": joblib.load(os.path.join(MODELS_DIR, "eng_clf_high_perf_model.joblib")),
        "clustering": joblib.load(os.path.join(MODELS_DIR, "eng_clustering_bundle.joblib")),
    }

st.title("🎓 Impacto de Asistentes de IA en Estudiantes Universitarios")

dataset_mode = st.sidebar.radio(
    "Selecciona el Módulo / Dataset:",
    [
        "1. Panorama Universitario (50,000 estudiantes)",
        "2. Estudio Longitudinal de Ingeniería (16 semanas)"
    ]
)

if dataset_mode.startswith("1."):
    st.markdown(
        "Simulador interactivo basado en **50,000 registros universitarios** para predecir "
        "el riesgo de impacto perjudicial, retención de habilidades, cambio en el GPA y arquetipo estudiantil."
    )
    if not os.path.exists(os.path.join(MODELS_DIR, "clf_harmful_model.joblib")):
        st.error("Faltan modelos en `models/`. Ejecuta `python execute_analysis.py`.")
        st.stop()

    models = load_general_models()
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
    st.sidebar.subheader("Indicadores para Clustering")
    dep_score = st.sidebar.slider("Dependencia Percibida de IA (1-10)", 1, 10, 3)
    anx_score = st.sidebar.slider("Ansiedad en Exámenes (1-10)", 1, 10, 4)

    total_effort = genai_hours + trad_hours
    ai_ratio = genai_hours / (total_effort + 1e-5)

    input_df = pd.DataFrame([{
        "Major_Category": major, "Year_of_Study": year, "Pre_Semester_GPA": pre_gpa,
        "Primary_Use_Case": use_case, "Prompt_Engineering_Skill": prompt_skill,
        "Tool_Diversity": tool_div, "Paid_Subscription": paid_sub,
        "Institutional_Policy": policy, "Traditional_Study_Hours": trad_hours,
        "Weekly_GenAI_Hours": genai_hours, "Total_Effort_Hours": total_effort,
        "AI_Ratio": ai_ratio
    }])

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

    c_bundle = models["clustering"]
    c_input = np.array([[pre_gpa, pred_post_gpa, genai_hours, trad_hours, pred_retention, dep_score, tool_div, anx_score]])
    cluster_id = int(c_bundle["kmeans"].predict(c_bundle["scaler"].transform(c_input))[0])
    cluster_name = c_bundle["name_map"][cluster_id]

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
        st.write(f"- **Uso esperado promedio para tu perfil:** {pred_hours:.2f} h/semana en IA.")
    with c_right:
        st.subheader("💡 Recomendación Pedagógica")
        if harmful_prob >= 0.5 or burnout_pred == "High":
            st.warning("Riesgo elevado de dependencia o agotamiento. Reduce las horas de IA por debajo de 10 h/semana y refuerza el estudio autónomo.")
        elif pred_retention >= 80:
            st.success("Equilibrio óptimo entre estudio tradicional y uso estratégico de IA.")
        else:
            st.info("Uso moderado y estable. Combina la IA con técnicas de autoevaluación para elevar la retención.")

else:
    st.markdown(
        "Simulador basado en el **estudio longitudinal de 16 semanas (2,048 registros / 128 estudiantes)** "
        "en programas de Ingeniería para predecir la calificación semanal (`Assignment Score`), probabilidad de "
        "desempeño sobresaliente (>=75) y arquetipo longitudinal."
    )
    if not os.path.exists(os.path.join(MODELS_DIR, "eng_reg_score_model.joblib")):
        st.error("Faltan modelos de Ingeniería en `models/`. Ejecuta `python analyze_engineering_dataset.py`.")
        st.stop()

    eng_models = load_engineering_models()
    st.sidebar.header("Parámetros de la Sesión (Ingeniería)")
    course = st.sidebar.selectbox(
        "Programa de Ingeniería",
        ["Systems Engineering", "Electronic Engineering", "Processes Engineering", "Environmental Engineering"]
    )
    activity = st.sidebar.selectbox(
        "Tipo de Actividad",
        ["Case Study Analysis", "Engineering Design Report", "Multi-Step Engineering Problem-Solving", "Experimental Data Analysis"]
    )
    week = st.sidebar.slider("Semana del Semestre", 1, 16, 8)
    ai_access = st.sidebar.checkbox("Tuvo Acceso/Uso de IA esta semana", value=True)

    if ai_access:
        q_count = st.sidebar.slider("AI Query Count (Consultas)", 1, 38, 12)
        reliance = st.sidebar.slider("AI Response Reliance Score (Dependencia)", 0, 100, 45)
        q_depth = st.sidebar.slider("AI Query Depth & Structure Score", 0, 100, 75)
        q_eff = st.sidebar.slider("AI Query Efficiency Score", 0, 50, 7)
        refinement = st.sidebar.slider("Prompt Refinement Depth Score", 0, 90, 50)
        resp_comp = st.sidebar.slider("AI Response Complexity Score", 0, 95, 65)
        resp_util = st.sidebar.slider("AI Response Utility Score", 0, 100, 85)
        prob_solv = st.sidebar.slider("AI-Driven Problem-Solving Score", 0, 80, 55)
    else:
        q_count, reliance, q_depth, q_eff, refinement, resp_comp, resp_util, prob_solv = 0, 0, 0, 0, 0, 0, 0, 0

    struct_comp = st.sidebar.slider("Structural Complexity Score (Trabajo)", 30, 90, 70)
    richness = st.sidebar.slider("Content Richness Score (Riqueza de Contenido)", 30, 90, 70)

    eng_df = pd.DataFrame([{
        'Course': course, 'Week': week, 'AI Access': int(ai_access),
        'Activity Type': activity, 'AI Query Count': q_count,
        'AI Response Reliance Score': reliance, 'AI Query Depth & Structure Score': q_depth,
        'AI Query Efficiency Score': q_eff, 'Prompt Refinement Depth Score': refinement,
        'AI Response Complexity Score': resp_comp, 'AI Response Utility Score': resp_util,
        'AI-Driven Problem-Solving Score': prob_solv,
        'Structural Complexity Score': struct_comp, 'Content Richness Score': richness
    }])

    pred_score = float(np.clip(eng_models["reg_score"].predict(eng_df)[0], 0, 100))
    prob_high = float(eng_models["clf_high_perf"].predict_proba(eng_df)[0, 1])

    eb = eng_models["clustering"]
    c_in = np.array([[0.90, 1.0 if ai_access else 0.0, pred_score, q_count, reliance, refinement, q_eff]])
    c_id = int(eb["kmeans"].predict(eb["scaler"].transform(c_in))[0])
    c_name = eb["name_map"][c_id]

    col1, col2, col3 = st.columns(3)
    col1.metric("Calificación Estimada (Assignment Score)", f"{pred_score:.1f} / 100")
    col2.metric("Prob. Alto Desempeño (>= 75)", f"{prob_high*100:.1f}%",
                "Sobresaliente" if prob_high >= 0.5 else "Estándar / Reforzar")
    col3.metric("Acceso a IA en la Sesión", "Activo" if ai_access else "Sin IA")

    st.markdown("---")
    st.subheader("🧩 Arquetipo Longitudinal Estimado")
    st.info(f"**{c_name}**")
    if ai_access and reliance > 60 and refinement < 40:
        st.warning("Alta dependencia de respuesta (`Reliance > 60`) con bajo refinamiento de *prompts*. En este dataset, la dependencia pasiva reduce la calificación; se recomienda iterar y refinar los prompts.")
    elif ai_access and refinement >= 50:
        st.success("Buen nivel de refinamiento de *prompts* (`Prompt Refinement >= 50`), el factor con mayor impacto positivo en la calificación (`r = 0.555`).")
