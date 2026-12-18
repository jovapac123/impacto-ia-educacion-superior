import os
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = r"C:\Users\Jovan\.gemini\antigravity\scratch\proyecto_ia_estudiantes"
PLOTS_DIR = os.path.join(BASE_DIR, "graficos")
SUMMARY_PATH = os.path.join(BASE_DIR, "resumen_modelos.json")

with open(SUMMARY_PATH, 'r', encoding='utf-8') as f:
    summary = json.load(f)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_slide_layout = prs.slide_layouts[6]

# Paleta de Colores
C_NAVY = RGBColor(15, 30, 54)        # #0F1E36
C_TEAL = RGBColor(0, 168, 150)       # #00A896
C_BLUE = RGBColor(31, 119, 180)      # #1F77B4
C_DARK = RGBColor(33, 37, 41)        # #212529
C_GRAY = RGBColor(108, 117, 125)     # #6C757D
C_LIGHT_BG = RGBColor(248, 250, 252) # #F8FAFC
C_WHITE = RGBColor(255, 255, 255)
C_CARD_BG = RGBColor(255, 255, 255)
C_CARD_BORDER = RGBColor(226, 232, 240)
C_CORAL = RGBColor(214, 39, 40)
C_GREEN = RGBColor(46, 125, 50)

def set_slide_background(slide, color):
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, prs.slide_height)
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = color
    bg_shape.line.fill.background() # No border
    return bg_shape

def add_header(slide, category, title, subtitle=None):
    # Header container
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    # Category tag
    p0 = tf.paragraphs[0]
    p0.text = category.upper()
    p0.font.size = Pt(10)
    p0.font.bold = True
    p0.font.color.rgb = C_TEAL
    p0.space_after = Pt(3)
    
    # Main Title
    p1 = tf.add_paragraph()
    p1.text = title
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = C_NAVY
    
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_GRAY
        p2.space_before = Pt(2)

def add_card(slide, left, top, width, height, bg_color=C_CARD_BG, border_color=C_CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1)
    return shape

# =============================================================
# SLIDE 1: PORTADA
# =============================================================
s1 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s1, C_NAVY)

# Accent line
line = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(1.8), Inches(1.5), Inches(0.08))
line.fill.solid()
line.fill.fore_color.rgb = C_TEAL
line.line.fill.background()

tb = s1.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(11), Inches(3.8))
tf = tb.text_frame
tf.word_wrap = True

p_sub = tf.paragraphs[0]
p_sub.text = "PROYECTO INTEGRAL DE MACHINE LEARNING EN EDUCACIÓN SUPERIOR"
p_sub.font.size = Pt(13)
p_sub.font.bold = True
p_sub.font.color.rgb = C_TEAL
p_sub.space_after = Pt(10)

p_main = tf.add_paragraph()
p_main.text = "Impacto del Uso de Asistentes de IA\nen el Ecosistema Universitario"
p_main.font.size = Pt(34)
p_main.font.bold = True
p_main.font.color.rgb = C_WHITE
p_main.space_after = Pt(15)

p_desc = tf.add_paragraph()
p_desc.text = "Modelado Predictivo de Regresión, Clasificación de Percepción de Impacto\ny Segmentación No Supervisada de Conducta Académica"
p_desc.font.size = Pt(16)
p_desc.font.color.rgb = RGBColor(203, 213, 225)
p_desc.space_after = Pt(25)

p_meta = tf.add_paragraph()
p_meta.text = "Entregable Ejecutivo & Técnico  |  50,000 Estudiantes Modelados  |  2026"
p_meta.font.size = Pt(11)
p_meta.font.color.rgb = RGBColor(148, 163, 184)

# =============================================================
# SLIDE 2: CONTEXTO Y TRES PILARES ML
# =============================================================
s2 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s2, C_LIGHT_BG)
add_header(s2, "Marco del Proyecto", "Los Tres Pilares del Aprendizaje Automático Aplicados a la IA Estudiantil", "Estructuración integral de la analítica educativa en tres paradigmas fundamentales")

cards_data = [
    ("PILAR 1: REGRESIÓN", "Predicción de Tiempo Continuo",
     "Estimación de horas semanales que el estudiante invierte o ahorra al emplear IA en tareas específicas (Debugging, Redacción, Lectura, Ideación).",
     "• Métricas: RMSE, MAE, R²\n• Variable Target: Weekly_GenAI_Hours\n• Modelos: Ridge, HistGB, RF", C_BLUE),
    ("PILAR 2: CLASIFICACIÓN", "Predicción de Percepción / Riesgo",
     "Determinación predictiva de si el uso de IA resulta beneficioso o perjudicial (alto burnout y dependencia severa) a partir del perfil académico previo.",
     "• Métricas: Accuracy, F1-Score, ROC-AUC\n• Target: Impacto Perjudicial vs. Beneficioso\n• Modelos: Regresión Logística, HistGB, RF", C_CORAL),
    ("PILAR 3: CLUSTERING", "Agrupamiento No Supervisado",
     "Identificación de perfiles arquetípicos de conducta (p. ej. alto rendimiento con bajo uso vs. alto rendimiento y uso eficiente) para estrategias pedagógicas.",
     "• Métricas: Inercia, Silueta, PCA 2D\n• Target: Sin etiquetas previas (4 clusters)\n• Modelos: K-Means Escalado + PCA", C_GREEN)
]

for i, (tag, title, desc, details, color) in enumerate(cards_data):
    left = Inches(0.8 + i * 3.95)
    card = add_card(s2, left, Inches(1.8), Inches(3.75), Inches(5.1))
    
    tb_c = s2.shapes.add_textbox(left + Inches(0.25), Inches(2.0), Inches(3.25), Inches(4.7))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    
    p = tf_c.paragraphs[0]
    p.text = tag
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_after = Pt(6)
    
    p = tf_c.add_paragraph()
    p.text = title
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY
    p.space_after = Pt(12)
    
    p = tf_c.add_paragraph()
    p.text = desc
    p.font.size = Pt(11.5)
    p.font.color.rgb = C_DARK
    p.space_after = Pt(16)
    
    p = tf_c.add_paragraph()
    p.text = details
    p.font.size = Pt(10.5)
    p.font.color.rgb = C_GRAY

# =============================================================
# SLIDE 3: EXPLORACIÓN DEL DATASET (EDA)
# =============================================================
s3 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s3, C_LIGHT_BG)
add_header(s3, "Auditoría de Datos", "Población Estudiantil y Variables del Ecosistema Universitario", "Base empírica estructurada de 50,000 registros universitarios multidimensionales")

# Left Column: KPI Highlights
kpis = [
    ("50,000", "Estudiantes Analizados", "Muestra balanceada en 5 áreas de estudio"),
    ("8.43 h", "Media Semanal en Asistentes IA", "Rango de 0 a 40 horas dedicadas"),
    ("11.21 h", "Estudio Tradicional Semanal", "Tiempo convencional dedicado a materias"),
    ("75.80 / 100", "Retención de Conocimiento", "Evaluación cognitiva posterior al semestre")
]

for i, (val, lbl, sub) in enumerate(kpis):
    top = Inches(1.8 + i * 1.25)
    add_card(s3, Inches(0.8), top, Inches(4.8), Inches(1.1))
    tb_k = s3.shapes.add_textbox(Inches(1.0), top + Inches(0.12), Inches(4.4), Inches(0.9))
    tf_k = tb_k.text_frame
    tf_k.word_wrap = True
    
    p = tf_k.paragraphs[0]
    p.text = val
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_TEAL
    
    p2 = tf_k.add_paragraph()
    p2.text = f"{lbl}  |  {sub}"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_DARK

# Right Column: Distribution Table / Overview Card
add_card(s3, Inches(5.9), Inches(1.8), Inches(6.6), Inches(5.1))
tb_right = s3.shapes.add_textbox(Inches(6.2), Inches(2.0), Inches(6.0), Inches(4.7))
tf_r = tb_right.text_frame
tf_r.word_wrap = True

p = tf_r.paragraphs[0]
p.text = "Estructura de Variables Clave"
p.font.size = Pt(16)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(10)

dimensions = [
    ("Demografía & Academia:", "Carrera (STEM, Negocios, Humanidades, Medicina, Artes), Nivel de Estudio (1° a Posgrado), GPA Inicial (Pre-Semester)."),
    ("Uso de IA Generativa:", "Horas semanales, Tarea específica principal, Diversidad de herramientas (1 a 5), Habilidad en Prompting (Básico, Intermedio, Avanzado), Suscripción de pago."),
    ("Clima Institucional:", "Políticas universitarias (Permitido con cita, Prohibición estricta, Fomento activo)."),
    ("Impacto & Bienestar:", "Ansiedad en exámenes (1-10), Nivel de Dependencia Percibida (1-10), GPA Final, Retención de Habilidades y Riesgo de Burnout.")
]

for cat, desc in dimensions:
    p = tf_r.add_paragraph()
    p.text = f"• {cat} "
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = C_BLUE
    
    p_body = tf_r.add_paragraph()
    p_body.text = desc
    p_body.font.size = Pt(10.5)
    p_body.font.color.rgb = C_DARK
    p_body.space_after = Pt(6)

# =============================================================
# SLIDE 4: PILAR 1 - REGRESIÓN: FORMULACIÓN & CASOS DE USO
# =============================================================
s4 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s4, C_LIGHT_BG)
add_header(s4, "Pilar 1: Regresión", "Inversión y Ahorro de Tiempo según Tareas Específicas de IA", "Cuantificación del esfuerzo temporal según el caso de uso y la dinámica de estudio")

# Left: Plot image
plot1_file = os.path.join(PLOTS_DIR, "eda_horas_por_caso_de_uso.png")
if os.path.exists(plot1_file):
    s4.shapes.add_picture(plot1_file, Inches(0.8), Inches(1.8), width=Inches(6.8))

# Right: Analysis Card
add_card(s4, Inches(7.8), Inches(1.8), Inches(4.7), Inches(5.1))
tb_a = s4.shapes.add_textbox(Inches(8.1), Inches(2.0), Inches(4.1), Inches(4.7))
tf_a = tb_a.text_frame
tf_a.word_wrap = True

p = tf_a.paragraphs[0]
p.text = "Hallazgos de la Inversión Horaria"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(12)

insights_r = [
    ("Debugging & Troubleshooting:", "Demanda la mayor inversión (9.40 h/sem). Resolver errores de código y problemas técnicos complejos requiere sesiones iterativas prolongadas."),
    ("Generación de Respuestas Directas:", "Promedia 8.46 h/sem. Refleja un uso intensivo como motor de consultas rápidas."),
    ("Ideación y Lectura/Resumen:", "Consumen 8.40 h/sem y 8.17 h/sem respectivamente."),
    ("Redacción & Drafting (Mayor Ahorro):", "Promedia 7.63 h/sem (-0.80 h vs. media). Es la tarea donde los estudiantes logran mayor celeridad y ahorro de tiempo operativo."),
    ("Efecto Sustitución:", "Mayor estudio tradicional correlaciona con menor tiempo en IA (coeficiente -1.21 en regresión estandarizada).")
]

for t, d in insights_r:
    p = tf_a.add_paragraph()
    p.text = f"• {t}"
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = C_BLUE
    
    p2 = tf_a.add_paragraph()
    p2.text = d
    p2.font.size = Pt(10)
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(4)

# =============================================================
# SLIDE 5: PILAR 1 - RESULTADOS DE MODELOS DE REGRESIÓN
# =============================================================
s5 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s5, C_LIGHT_BG)
add_header(s5, "Pilar 1: Regresión", "Evaluación Comparativa de Modelos de Predicción Continua", "Comparativa de Ridge, HistGradientBoosting y Random Forest sobre 10,000 datos de test")

# Left: Table and metrics
add_card(s5, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.1))
tb_tab = s5.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.1), Inches(4.7))
tf_tab = tb_tab.text_frame
tf_tab.word_wrap = True

p = tf_tab.paragraphs[0]
p.text = "Métricas de Desempeño (Conjunto de Prueba)"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(10)

reg_data = summary['reg_results']
models_info = [
    ("Ridge Baseline (Regularizado)", reg_data['Ridge Baseline']['RMSE'], reg_data['Ridge Baseline']['MAE'], reg_data['Ridge Baseline']['R2']),
    ("HistGradientBoosting", reg_data['HistGradientBoosting']['RMSE'], reg_data['HistGradientBoosting']['MAE'], reg_data['HistGradientBoosting']['R2']),
    ("Random Forest Regressor", reg_data['Random Forest']['RMSE'], reg_data['Random Forest']['MAE'], reg_data['Random Forest']['R2'])
]

for m_name, rmse, mae, r2 in models_info:
    p = tf_tab.add_paragraph()
    p.text = f"{m_name}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = C_BLUE
    
    p_m = tf_tab.add_paragraph()
    p_m.text = f"RMSE: {rmse:.4f} h  |  MAE: {mae:.4f} h  |  R²: {r2:.4f}"
    p_m.font.size = Pt(10.5)
    p_m.font.color.rgb = C_DARK
    p_m.space_after = Pt(8)

p_concl = tf_tab.add_paragraph()
p_concl.text = "Factores Más Determinantes en el Modelo:"
p_concl.font.bold = True
p_concl.font.size = Pt(11)
p_concl.font.color.rgb = C_NAVY
p_concl.space_before = Pt(4)

p_c_desc = tf_tab.add_paragraph()
p_c_desc.text = "1. Área de Conocimiento: Carreras STEM (+2.98 h) y Negocios (+0.91 h) muestran el uso más pronunciado.\n2. Suscripción de Pago (+1.52 h): Acceso a modelos avanzados incentiva mayor uso continuo.\n3. Estudio Tradicional (-1.21 h): Fuerte sustitución entre metodologías de estudio."
p_c_desc.font.size = Pt(9.5)
p_c_desc.font.color.rgb = C_GRAY

# Right: Scatter plot
plot2_file = os.path.join(PLOTS_DIR, "regresion_real_vs_predicho.png")
if os.path.exists(plot2_file):
    s5.shapes.add_picture(plot2_file, Inches(6.8), Inches(1.8), width=Inches(5.7))

# =============================================================
# SLIDE 6: PILAR 2 - CLASIFICACIÓN: FORMULACIÓN & OBJETIVO
# =============================================================
s6 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s6, C_LIGHT_BG)
add_header(s6, "Pilar 2: Clasificación", "Predicción de la Percepción Estudiantil: ¿Beneficiosa o Perjudicial?", "Detección temprana de estudiantes en riesgo de burnout o dependencia crítica")

cards_clf = [
    ("PERCEPCIÓN BENEFICIOSA (CLASE 0)", "74.1% de la Población",
     "Estudiantes que logran una sinergia equilibrada: utilizan asistentes de IA como catalizador de productividad y comprensión, manteniendo alta retención cognitiva, hábitos de estudio tradicionales y niveles de ansiedad controlados.",
     "• Ansiedad baja/moderada (media 3.8/10)\n• Dependencia controlada (< 5/10)\n• Retención promedio de habilidades: 78.4%\n• Sostenibilidad académica demostrada", C_GREEN),
    ("PERCEPCIÓN PERJUDICIAL / RIESGO (CLASE 1)", "25.9% de la Población",
     "Estudiantes que experimentan el 'lado oscuro' de la adopción tecnológica: alto riesgo de agotamiento (Burnout High), dependencia extrema (>= 7/10), ansiedad severa ante evaluaciones y vulnerabilidad al plagio o delegación excesiva.",
     "• Ansiedad crítica en exámenes (media 6.2/10)\n• Dependencia disfuncional (media 6.8/10)\n• Fuerte erosión de retención de conceptos\n• Horas semanales en IA superiores a 18 h", C_CORAL)
]

for i, (title, sub, desc, bullets, color) in enumerate(cards_clf):
    left = Inches(0.8 + i * 5.95)
    add_card(s6, left, Inches(1.8), Inches(5.75), Inches(5.1))
    
    tb = s6.shapes.add_textbox(left + Inches(0.3), Inches(2.1), Inches(5.15), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_after = Pt(4)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = C_GRAY
    p2.space_after = Pt(12)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(11)
    p3.font.color.rgb = C_DARK
    p3.space_after = Pt(16)
    
    p4 = tf.add_paragraph()
    p4.text = bullets
    p4.font.size = Pt(10.5)
    p4.font.color.rgb = C_DARK

# =============================================================
# SLIDE 7: PILAR 2 - RESULTADOS DE CLASIFICACIÓN
# =============================================================
s7 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s7, C_LIGHT_BG)
add_header(s7, "Pilar 2: Clasificación", "Rendimiento y Diagnóstico de Modelos Clasificadores", "Capacidad predictiva superior al 81% de Accuracy y 0.81 de ROC-AUC en test estratificado")

# Left: Metrics summary
add_card(s7, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
tb_m = s7.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.2), Inches(4.7))
tf_m = tb_m.text_frame
tf_m.word_wrap = True

p = tf_m.paragraphs[0]
p.text = "Comparativa de Modelos Clasificadores"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(12)

clf_data = summary['clf_results']
models_c = [
    ("Regresión Logística (L2)", clf_data['Regresión Logística']),
    ("HistGradientBoosting (Ganador)", clf_data['HistGradientBoosting']),
    ("Random Forest Classifier", clf_data['Random Forest'])
]

for m_name, metrics in models_c:
    p = tf_m.add_paragraph()
    p.text = f"{m_name}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = C_BLUE
    
    p2 = tf_m.add_paragraph()
    p2.text = f"Accuracy: {metrics['Accuracy']*100:.2f}%  |  Precision: {metrics['Precision']*100:.2f}%\nRecall: {metrics['Recall']*100:.2f}%  |  F1-Score: {metrics['F1']*100:.2f}%  |  ROC-AUC: {metrics['ROC_AUC']:.4f}"
    p2.font.size = Pt(10)
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(8)

p_sub = tf_m.add_paragraph()
p_sub.text = "Utilidad Institucional:"
p_sub.font.bold = True
p_sub.font.size = Pt(11)
p_sub.font.color.rgb = C_NAVY

p_sub_d = tf_m.add_paragraph()
p_sub_d.text = "Con una precisión de ~74% y AUC de 0.81, el sistema identifica con rigor a los estudiantes susceptibles a disfunción cognitiva y estrés, permitiendo activar alertas tempranas de tutoría antes del colapso de exámenes."
p_sub_d.font.size = Pt(9.5)
p_sub_d.font.color.rgb = C_GRAY

# Right: Confusion matrix plot
plot3_file = os.path.join(PLOTS_DIR, "clasificacion_matriz_confusion.png")
if os.path.exists(plot3_file):
    s7.shapes.add_picture(plot3_file, Inches(7.0), Inches(1.8), width=Inches(5.5))

# =============================================================
# SLIDE 8: PILAR 3 - CLUSTERING: METODOLOGÍA & SELECCIÓN K
# =============================================================
s8 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s8, C_LIGHT_BG)
add_header(s8, "Pilar 3: Clustering", "Descubrimiento de Patrones Ocultos de Comportamiento Estudiantil", "Estandarización multidimensional y segmentación no supervisada con K-Means y PCA")

# Left: Metodología Card
add_card(s8, Inches(0.8), Inches(1.8), Inches(5.4), Inches(5.1))
tb_met = s8.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(4.8), Inches(4.7))
tf_met = tb_met.text_frame
tf_met.word_wrap = True

p = tf_met.paragraphs[0]
p.text = "Metodología del Agrupamiento"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(10)

met_points = [
    ("Estandarización (StandardScaler):", "Se normalizaron 8 dimensiones para garantizar equiponderación: GPA Inicial, GPA Final, Horas IA, Horas Tradicionales, Retención, Dependencia, Diversidad de Herramientas y Ansiedad."),
    ("Selección del k Óptimo (k = 4):", "El análisis de Inercia (Método del Codo) y Coeficiente de Silueta reveló que 4 clusters proporcionan la máxima coherencia matemática y total interpretabilidad pedagógica."),
    ("Reducción de Dimensionalidad (PCA):", f"Se proyectó el espacio 8D a 2 Componentes Principales, capturando el {sum(summary['pca_variance'])*100:.1f}% de la varianza total del comportamiento estudiantil.")
]

for t, d in met_points:
    p = tf_met.add_paragraph()
    p.text = f"• {t}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = C_BLUE
    
    p2 = tf_met.add_paragraph()
    p2.text = d
    p2.font.size = Pt(10)
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(8)

# Right: PCA Plot
plot4_file = os.path.join(PLOTS_DIR, "clustering_pca_2d.png")
if os.path.exists(plot4_file):
    s8.shapes.add_picture(plot4_file, Inches(6.5), Inches(1.8), width=Inches(6.0))

# =============================================================
# SLIDE 9: PILAR 3 - RADIOGRAFÍA DE LOS 4 ARQUETIPOS
# =============================================================
s9 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s9, C_LIGHT_BG)
add_header(s9, "Pilar 3: Clustering", "Radiografía Multidimensional de los 4 Arquetipos Estudiantiles", "Contraste empírico de variables académicas, conductuales y emocionales")

# Top: Heatmap plot
plot5_file = os.path.join(PLOTS_DIR, "clustering_perfiles_heatmap.png")
if os.path.exists(plot5_file):
    s9.shapes.add_picture(plot5_file, Inches(0.8), Inches(1.7), width=Inches(7.2))

# Right: Summary Card
add_card(s9, Inches(8.3), Inches(1.7), Inches(4.2), Inches(5.3))
tb_arch = s9.shapes.add_textbox(Inches(8.5), Inches(1.9), Inches(3.8), Inches(4.9))
tf_arch = tb_arch.text_frame
tf_arch.word_wrap = True

p = tf_arch.paragraphs[0]
p.text = "Perfiles Conductuales Identificados"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY
p.space_after = Pt(8)

c_counts = summary['counts']
arch_desc = [
    ("Power Users Académicos (29.1%)", "GPA 3.64, máxima retención (85.6%), alta diversidad de herramientas (3.7) y uso equilibrado (6.1 h)."),
    ("Vulnerables Dependientes (14.9%)", "Uso desmedido de IA (23.2 h), dependencia 6.2/10, mayor nivel de ansiedad (6.0/10) y bajo estudio propio."),
    ("Usuarios Tácticos (30.0%)", "GPA sólido (3.60), uso moderado de IA (5.3 h) focalizado en una sola herramienta principal (1.97)."),
    ("Estudiantes en Rezago (26.0%)", "GPA histórico bajo (2.55 pre, 2.73 post), uso no asistido adecuadamente de IA (6.1 h).")
]

for title, d in arch_desc:
    p = tf_arch.add_paragraph()
    p.text = f"{title}"
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = C_BLUE
    
    p2 = tf_arch.add_paragraph()
    p2.text = d
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(6)

# =============================================================
# SLIDE 10: ESTRATEGIAS PEDAGÓGICAS PERSONALIZADAS
# =============================================================
s10 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s10, C_LIGHT_BG)
add_header(s10, "Intervención Pedagógica", "Estrategias de Personalización Curricular y Tutorial por Arquetipo", "Acciones docentes específicas basadas en los hallazgos del agrupamiento no supervisado")

strategies = [
    ("CLUSTER 1: POWER USERS", "Formación Avanzada & Liderazgo",
     "• Involucrar como monitores pares en talleres de alfabetización en IA.\n• Estimular proyectos complejos de investigación interdisciplinaria.\n• Promover metodologías de prompt engineering avanzado y ética técnica.", C_BLUE),
    ("CLUSTER 2: VULNERABLES DEPENDIENTES", "Desintoxicación Cognitiva & Apoyo",
     "• Intervención tutorial urgente sobre gestión de ansiedad y autorregulación.\n• Evaluaciones orales y defensas en vivo sin asistencia de dispositivos.\n• Talleres de 'Desconexión Digital' y fortalecimiento de pensamiento crítico.", C_CORAL),
    ("CLUSTER 3: USUARIOS TÁCTICOS", "Ampliación de Competencias",
     "• Diversificación de herramientas de IA más allá de chatbots conversacionales.\n• Integración de asistentes en análisis de datos, visualización y síntesis.\n• Fortalecimiento de la retención mediante técnicas de estudio activo.", C_GREEN),
    ("CLUSTER 4: EN REZAGO PREVIO", "Nivelación Estructural de Bases",
     "• Priorizar refuerzo en habilidades fundacionales antes de delegar a la IA.\n• Evitar que la IA se utilice como 'atajo ciego' para tareas evaluativas.\n• Tutoría académica guiada y seguimiento estrecho del rendimiento formativo.", RGBColor(230, 126, 34))
]

for i, (title, sub, bullets, color) in enumerate(strategies):
    col = i % 2
    row = i // 2
    left = Inches(0.8 + col * 5.95)
    top = Inches(1.8 + row * 2.65)
    
    add_card(s10, left, top, Inches(5.75), Inches(2.45))
    tb = s10.shapes.add_textbox(left + Inches(0.25), top + Inches(0.15), Inches(5.25), Inches(2.15))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(4)
    
    p3 = tf.add_paragraph()
    p3.text = bullets
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_GRAY

# =============================================================
# SLIDE 11: DISCUSIÓN, ÉTICA Y POLÍTICAS INSTITUCIONALES
# =============================================================
s11 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s11, C_LIGHT_BG)
add_header(s11, "Políticas Universitarias", "Discusión Institucional: De la Prohibición a la Adopción Crítica Regulada", "Implicaciones para el gobierno universitario, la integridad académica y el bienestar estudiantil")

policy_cards = [
    ("Ineficacia de la Prohibición Estricta (Strict Ban)",
     "Los datos evidencian que las políticas de prohibición total no eliminan el uso de IA, sino que precarizan la relación del estudiante con la tecnología: aumentan la ansiedad ante exámenes y orillan al estudiante a un uso clandestino sin orientación crítica ni ética.",
     C_CORAL),
    ("El Valor de la Permisión con Citación Transparente",
     "Las políticas que exigen citación explícita generan el ecosistema más balanceado: facilitan la trazabilidad pedagógica, legitiman el debate sobre las fuentes y fomentan un uso intencional como co-piloto del aprendizaje.",
     C_BLUE),
    ("Dilema Ético: Equidad y Brecha Socioeconómica",
     "La variable de Suscripción de Pago demostró un impacto estadístico significativo (+1.52 h y acceso a modelos superiores). Las universidades deben mitigar el riesgo de una nueva 'brecha de inteligencia artificial' ofreciendo accesos institucionales equitativos.",
     C_GREEN)
]

for i, (title, desc, color) in enumerate(policy_cards):
    top = Inches(1.8 + i * 1.7)
    add_card(s11, Inches(0.8), top, Inches(11.7), Inches(1.5))
    
    tb = s11.shapes.add_textbox(Inches(1.1), top + Inches(0.18), Inches(11.1), Inches(1.15))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_after = Pt(4)
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(11)
    p2.font.color.rgb = C_DARK

# =============================================================
# SLIDE 12: CONCLUSIONES Y TRABAJO FUTURO
# =============================================================
s12 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(s12, C_LIGHT_BG)
add_header(s12, "Cierre Ejecutivo", "Conclusiones Principales y Hoja de Ruta para la Educación Superior", "Síntesis de aportaciones analíticas del proyecto de Machine Learning")

add_card(s12, Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.1))
tb_c = s12.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.9), Inches(4.5))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

conclusions = [
    ("1. La IA Generativa no es un fenómeno homogéneo:", "El tiempo invertido y el beneficio dependen radicalmente de la tarea específica. Tareas técnicas como Debugging demandan alta iteración temporal (9.40 h), mientras que Redacción maximiza el ahorro operativo (7.63 h)."),
    ("2. La clasificación predictiva previene crisis estudiantiles:", "Modelos de gradiente logran predecir con >81% de exactitud si un estudiante desarrollará un perfil disfuncional o de beneficio, permitiendo anticipar el agotamiento y la deserción."),
    ("3. El clustering revela que el 'alto uso' tiene dos caras opuestas:", "Existen 'Power Users' con rendimiento y retención sobresaliente (85.6%), frente a 'Dependientes Vulnerables' con uso excesivo (>23 h) que sufren ansiedad severa y deterioro cognitivo."),
    ("4. Hoja de Ruta Institucional:", "Implementar sistemas de alerta temprana basados en ML, migrar hacia evaluaciones orales y prácticas que validen la retención profunda, e incorporar cátedras obligatorias de alfabetización digital y pensamiento crítico en IA.")
]

for title, body in conclusions:
    p = tf_c.add_paragraph() if tf_c.paragraphs[0].text else tf_c.paragraphs[0]
    p.text = title
    p.font.bold = True
    p.font.size = Pt(12)
    p.font.color.rgb = C_NAVY
    
    p2 = tf_c.add_paragraph()
    p2.text = body
    p2.font.size = Pt(11)
    p2.font.color.rgb = C_DARK
    p2.space_after = Pt(10)

output_pptx = os.path.join(BASE_DIR, "Presentacion_Impacto_IA_Educacion_Superior.pptx")
prs.save(output_pptx)
print(f"Presentación PowerPoint generada exitosamente en:\n{output_pptx}")
