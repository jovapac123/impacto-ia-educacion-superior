import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = r"C:\Users\Jovan\.gemini\antigravity\scratch\proyecto_ia_estudiantes"
OUTPUT_PPTX = os.path.join(BASE_DIR, "Bitacora_Avance_10_al_29_Diciembre.pptx")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Paleta Corporativa / Académica
C_NAVY = RGBColor(15, 30, 54)        # #0F1E36
C_TEAL = RGBColor(0, 168, 150)       # #00A896
C_BLUE = RGBColor(31, 119, 180)      # #1F77B4
C_DARK = RGBColor(33, 37, 41)        # #212529
C_GRAY = RGBColor(100, 116, 139)     # #64748B
C_LIGHT_BG = RGBColor(248, 250, 252) # #F8FAFC
C_WHITE = RGBColor(255, 255, 255)
C_BORDER = RGBColor(226, 232, 240)
C_GREEN = RGBColor(46, 125, 50)
C_AMBER = RGBColor(217, 119, 6)
C_PURPLE = RGBColor(109, 40, 217)

def set_bg(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()

def add_header(slide, tag, title, subtitle):
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.7), Inches(1.1))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    p0.text = tag.upper()
    p0.font.size = Pt(10)
    p0.font.bold = True
    p0.font.color.rgb = C_TEAL
    p0.space_after = Pt(2)

    p1 = tf.add_paragraph()
    p1.text = title
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = C_NAVY

    p2 = tf.add_paragraph()
    p2.text = subtitle
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = C_GRAY
    p2.space_before = Pt(2)

def add_card(slide, left, top, width, height, border_color=C_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = C_WHITE
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1)
    return shape

def add_footer(slide, page_num, total_pages):
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.7), Inches(0.3))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = f"Bitácora de Avance (10 – 29 de Diciembre 2026)  |  Proyecto ML: Impacto de IA en Educación Superior  |  Diapositiva {page_num} de {total_pages}"
    p.font.size = Pt(9)
    p.font.color.rgb = C_GRAY
    p.alignment = PP_ALIGN.RIGHT

# =============================================================
# SLIDE 1: PORTADA
# =============================================================
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1, C_NAVY)

bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(1.8), Inches(1.6), Inches(0.08))
bar.fill.solid()
bar.fill.fore_color.rgb = C_TEAL
bar.line.fill.background()

tb = s1.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.8), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "BITÁCORA DIARIA DE DESARROLLO Y SEGUIMIENTO"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_TEAL
p.space_after = Pt(10)

p = tf.add_paragraph()
p.text = "Avance Día a Día del Proyecto:\nIA Generativa en Educación Superior"
p.font.size = Pt(34)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(14)

p = tf.add_paragraph()
p.text = "Periodo de Registro: 10 al 29 de Diciembre de 2026 (20 Días)\nEvolución Integral: Dataset Base (50k), GitHub, Expansión v2.0, Dataset Ingeniería v3.0, Pruebas y Entrega"
p.font.size = Pt(15)
p.font.color.rgb = RGBColor(203, 213, 225)
p.space_after = Pt(24)

p = tf.add_paragraph()
p.text = "Repositorio: github.com/jovapac123/impacto-ia-educacion-superior  |  Equipo: jovapac123, jimeeeeeeeeeee, EdwinSotoSHz"
p.font.size = Pt(11)
p.font.color.rgb = RGBColor(148, 163, 184)

# =============================================================
# SLIDE 2: MAPA MAESTRO DE FASES (10 - 29 DIC)
# =============================================================
s2 = prs.slides.add_slide(blank_layout)
set_bg(s2, C_LIGHT_BG)
add_header(s2, "Visión General", "Cronograma Maestro por Fases (10 al 29 de Diciembre)", "Distribución de los 20 días de trabajo en cuatro etapas estratégicas")

phases = [
    ("FASE 1 (10 – 14 DIC)", "Exploración y Modelos Base (v1.0)", C_BLUE,
     "• Auditoría del dataset de 50,000 alumnos.\n• EDA por casos de uso y horas semanales.\n• Modelos iniciales de Regresión, Clasificación y Clustering (k=4).\n• Primer reporte y presentación ejecutiva .pptx."),
    ("FASE 2 (15 – 19 DIC)", "GitHub, Expansión v2.0 y Dataset Ing. (v3.0)", C_TEAL,
     "• Creación de repositorio e invitación a colaboradores.\n• Feature Engineering + Multi-Target + Balanceo.\n• Explicabilidad (XAI) y App Web en Streamlit.\n• Integración del dataset longitudinal de Ingeniería (16 semanas)."),
    ("FASE 3 (20 – 24 DIC)", "Pruebas, Validación y Refinamiento", C_AMBER,
     "• Pruebas unitarias sobre los 9 modelos .joblib.\n• Validación de flujos interactivos en Streamlit.\n• Ajuste de recomendaciones pedagógicas por perfil.\n• Sincronización y revisión de código con colaboradores."),
    ("FASE 4 (25 – 29 DIC)", "Cierre Técnico, Ensayo y Entrega Final", C_PURPLE,
     "• Revisión bibliográfica APA y reproducibilidad.\n• Pruebas end-to-end desde cero.\n• Preparación de guion de exposición y defensa.\n• Entrega final del ecosistema completo.")
]

for i, (tag, title, color, bullets) in enumerate(phases):
    col = i % 2
    row = i // 2
    left = Inches(0.8 + col * 5.95)
    top = Inches(1.75 + row * 2.6)
    add_card(s2, left, top, Inches(5.75), Inches(2.4), border_color=color)

    # Top accent bar
    accent = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(5.75), Inches(0.08))
    accent.fill.solid()
    accent.fill.fore_color.rgb = color
    accent.line.fill.background()

    tb = s2.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), Inches(5.25), Inches(2.05))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = tag
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_after = Pt(2)

    p2 = tf.add_paragraph()
    p2.text = title
    p2.font.size = Pt(14)
    p2.font.bold = True
    p2.font.color.rgb = C_NAVY
    p2.space_after = Pt(6)

    p3 = tf.add_paragraph()
    p3.text = bullets
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = C_DARK

add_footer(s2, 2, 13)

# =============================================================
# SLIDES 3 A 12: BITÁCORA DÍA A DÍA (2 DÍAS POR SLIDE = 20 DÍAS)
# =============================================================
days_data = [
    # Slide 3: 10 - 11 Dic
    ("Fase 1: Exploración y Base (v1.0)", "Bitácora Diaria: 10 y 11 de Diciembre",
     [
         ("10 DE DICIEMBRE", "Definición de Alcance y Auditoría de Datos", C_BLUE, "COMPLETADO",
          [
              "Revisión de literatura científica (Mollick, Kasneci, Cotton, Zawacki-Richter).",
              "Carga e inspección inicial del dataset de 50,000 registros y 16 columnas.",
              "Verificación de integridad: 0 valores nulos y análisis de tipos de datos.",
              "Definición de los 3 problemas de ML: Regresión, Clasificación y Clustering."
          ],
          "Entregable: Esquema de variables y matriz de correlaciones base."),
         ("11 DE DICIEMBRE", "Análisis Exploratorio (EDA) por Tareas", C_BLUE, "COMPLETADO",
          [
              "Análisis de horas semanales en IA según Primary_Use_Case y Major_Category.",
              "Hallazgo clave: Debugging requiere 9.40 h/sem (+0.97 h sobre la media).",
              "Copywriting/Drafting registra el mayor ahorro relativo (7.63 h/sem).",
              "Generación del primer gráfico comparativo a 300 DPI (eda_horas_por_caso_de_uso.png)."
          ],
          "Entregable: Gráfica EDA y tabla de medias por caso de uso.")
     ]),
    # Slide 4: 12 - 13 Dic
    ("Fase 1: Exploración y Base (v1.0)", "Bitácora Diaria: 12 y 13 de Diciembre",
     [
         ("12 DE DICIEMBRE", "Modelos Base: Regresión y Clasificación", C_BLUE, "COMPLETADO",
          [
              "Construcción de pipelines con StandardScaler y OneHotEncoder (split 80/20).",
              "Regresión (Weekly_GenAI_Hours): Ridge alcanza RMSE 7.879 h y R² = 0.083.",
              "Definición operativa de impacto perjudicial (Burnout High o Dependencia >= 7).",
              "Clasificación binaria: HistGradientBoosting logra Accuracy 81.28% y AUC 0.809."
          ],
          "Entregable: Métricas base y matriz de confusión inicial."),
         ("13 DE DICIEMBRE", "Clustering No Supervisado y Arquetipos", C_BLUE, "COMPLETADO",
          [
              "Estandarización de 8 variables conductuales y evaluación de K-Means (k=2..6).",
              "Selección de k=4 y proyección PCA 2D (48.81% de varianza explicada).",
              "Identificación de 4 arquetipos: Power Users (85.6% retención), Vulnerables (23.16 h IA), Tácticos y Rezago.",
              "Diseño de estrategias pedagógicas diferenciadas por cluster."
          ],
          "Entregable: Gráficas PCA 2D y Heatmap multidimensional.")
     ]),
    # Slide 5: 14 - 15 Dic
    ("Transición Fase 1 → Fase 2", "Bitácora Diaria: 14 y 15 de Diciembre",
     [
         ("14 DE DICIEMBRE", "Reporte Técnico y Presentación Ejecutiva v1.0", C_BLUE, "COMPLETADO",
          [
              "Redacción del primer reporte completo (Introducción, Metodología, Resultados, Discusión, Referencias).",
              "Automatización de la presentación ejecutiva de 12 diapositivas en PowerPoint (.pptx).",
              "Verificación visual de tablas, KPIs y gráficas incrustadas a 300 DPI.",
              "Cierre exitoso de la primera versión funcional (v1.0)."
          ],
          "Entregable: Reporte_Machine_Learning_IA_Educativa.md y Presentación .pptx."),
         ("15 DE DICIEMBRE", "Creación de Repositorio GitHub y Colaboración", C_TEAL, "COMPLETADO",
          [
              "Inicialización de repositorio Git local (.gitignore, requirements.txt, README.md).",
              "Creación del repositorio público en GitHub: impacto-ia-educacion-superior.",
              "Invitación enviada a los colaboradores: jimeeeeeeeeeee y EdwinSotoSHz.",
              "Primer push a la rama main con los 13 archivos base del proyecto."
          ],
          "Entregable: Repositorio activo en GitHub y acceso compartido.")
     ]),
    # Slide 6: 16 - 17 Dic
    ("Fase 2: Expansión v2.0", "Bitácora Diaria: 16 y 17 de Diciembre",
     [
         ("16 DE DICIEMBRE", "Feature Engineering y Regresión Multi-Target", C_TEAL, "COMPLETADO",
          [
              "Creación de 3 variables derivadas: Total_Effort_Hours, AI_Ratio y GPA_Change.",
              "Ajuste de hiperparámetros con RandomizedSearchCV (3-fold CV) en regresión.",
              "Expansión a nuevos objetivos: Skill_Retention_Score (R² = 0.2220) y GPA_Change.",
              "HistGradientBoosting logra explicar el 41.56% de la varianza en GPA_Change."
          ],
          "Entregable: Pipelines optimizados y métricas multi-target."),
         ("17 DE DICIEMBRE", "Balanceo de Clases, Burnout Multiclase y XAI", C_TEAL, "COMPLETADO",
          [
              "Aplicación de class_weight='balanced': Recall en riesgo sube de 45.7% a 67.63%.",
              "Implementación de clasificación multiclase para Burnout_Risk_Level (Low/Med/High).",
              "Análisis de explicabilidad (XAI) con permutation_importance sobre F1-Score.",
              "Evaluación formal de K-Means vs. GaussianMixture (GMM) con Silueta y Davies-Bouldin."
          ],
          "Entregable: Gráficas XAI, evaluación de k y modelos serializados (.joblib).")
     ]),
    # Slide 7: 18 - 19 Dic
    ("Fase 2: Dataset Longitudinal (v3.0)", "Bitácora Diaria: 18 y 19 de Diciembre",
     [
         ("18 DE DICIEMBRE", "Integración Dataset Longitudinal de Ingeniería", C_TEAL, "COMPLETADO",
          [
              "Auditoría de engineering_ai_weekly.xlsx (2,048 filas, 128 estudiantes x 16 semanas).",
              "Limpieza lógica: filtrado de 182 inasistencias e imputación en semanas sin IA.",
              "Validación estricta con GroupShuffleSplit por Student ID para evitar fuga longitudinal.",
              "Actualización de app.py en Streamlit con módulo dual (General e Ingeniería)."
          ],
          "Entregable: analyze_engineering_dataset.py, app.py dual y 3 modelos eng_*.joblib."),
         ("19 DE DICIEMBRE", "Evaluación Comparativa de Mejora y Reportes", C_TEAL, "COMPLETADO",
          [
              "Resultados en Ingeniería: HistGB logra R² = 0.3362 en calificación y AUC = 0.8495.",
              "XAI confirma que Prompt Refinement Depth Score (r = +0.555) domina sobre cantidad.",
              "Clustering longitudinal (k=3) casi duplica la cohesión (Silueta sube a 0.2733).",
              "Redacción de Reporte_Dataset_Ingenieria.md, Reporte_Implementacion_y_Mejora.md y Changelog."
          ],
          "Entregable: Documentación completa v3.0 sincronizada en GitHub.")
     ]),
    # Slide 8: 20 - 21 Dic
    ("Fase 3: Pruebas y Validación", "Bitácora Diaria: 20 y 21 de Diciembre",
     [
         ("20 DE DICIEMBRE", "Pruebas de Integridad sobre Modelos Serializados", C_AMBER, "PLANIFICADO",
          [
              "Verificación de carga y tiempo de inferencia de los 9 archivos .joblib en models/.",
              "Pruebas con casos extremos (0 horas de IA vs. 40 horas de IA; asistencia mínima).",
              "Validación de que no existan valores NaN o desbordamientos fuera de rango (0–100 / 0–4.0).",
              "Revisión de pesos de archivo para asegurar despliegue ágil en GitHub."
          ],
          "Meta: 100% de pruebas de inferencia aprobadas sin errores."),
         ("21 DE DICIEMBRE", "Pruebas Funcionales de la App en Streamlit", C_AMBER, "PLANIFICADO",
          [
              "Recorrido completo de usuario en app.py (Módulo 1: 50k alumnos y Módulo 2: Ingeniería).",
              "Comprobación de actualización reactiva de KPIs, alertas y arquetipos al mover sliders.",
              "Pruebas de usabilidad junto con los colaboradores (jimeeeeeeeeeee y EdwinSotoSHz).",
              "Ajuste de textos explicativos y mensajes de advertencia pedagógica."
          ],
          "Meta: Interfaz web validada y lista para demostración en vivo.")
     ]),
    # Slide 9: 22 - 23 Dic
    ("Fase 3: Pruebas y Refinamiento", "Bitácora Diaria: 22 y 23 de Diciembre",
     [
         ("22 DE DICIEMBRE", "Calibración de Umbrales y Reglas Pedagógicas", C_AMBER, "PLANIFICADO",
          [
              "Análisis de sensibilidad del umbral de clasificación (0.35 vs 0.50) para alertas tempranas.",
              "Refinamiento de las recomendaciones docentes para cada arquetipo estudiantil.",
              "Cruce de políticas institucionales (Strict_Ban vs Allowed_With_Citation) en ambos datasets.",
              "Documentación de casos de uso reales para la defensa del proyecto."
          ],
          "Meta: Reglas pedagógicas alineadas con métricas de riesgo."),
         ("23 DE DICIEMBRE", "Auditoría Visual de Gráficas y Reportes", C_AMBER, "PLANIFICADO",
          [
              "Revisión de las 12 gráficas en graficos/ (contraste, etiquetas, títulos y legibilidad).",
              "Estandarización de formato en Reporte_General.md, Reporte_de_Cambios.md y Guía.",
              "Verificación de enlaces internos y referencias cruzadas entre documentos del repo.",
              "Corrección de detalles menores de estilo y redacción."
          ],
          "Meta: Documentación uniforme y lista para revisión docente.")
     ]),
    # Slide 10: 24 - 25 Dic
    ("Transición Fase 3 → Fase 4", "Bitácora Diaria: 24 y 25 de Diciembre",
     [
         ("24 DE DICIEMBRE", "Sincronización Colaborativa en GitHub", C_AMBER, "PLANIFICADO",
          [
              "Revisión de commits y estado de la rama main con jimeeeeeeeeeee y EdwinSotoSHz.",
              "Limpieza de archivos temporales (mpl_cache/, archivos temporales de Office ~$).",
              "Actualización final de .gitignore para mantener el repositorio limpio.",
              "Etiquetado de versión estable previa al cierre."
          ],
          "Meta: Repositorio limpio, ordenado y sincronizado."),
         ("25 DE DICIEMBRE", "Revisión Bibliográfica y Reproducibilidad", C_PURPLE, "PLANIFICADO",
          [
              "Validación de citas y referencias en formato APA 7.ª edición.",
              "Verificación de versiones exactas de librerías en requirements.txt.",
              "Comprobación de rutas relativas en scripts para ejecución multiplataforma.",
              "Revisión de licencia y guía rápida en README.md."
          ],
          "Meta: Proyecto 100% reproducible por cualquier evaluador.")
     ]),
    # Slide 11: 26 - 27 Dic
    ("Fase 4: Cierre y Ensayo", "Bitácora Diaria: 26 y 27 de Diciembre",
     [
         ("26 DE DICIEMBRE", "Prueba End-to-End en Entorno Limpio", C_PURPLE, "PLANIFICADO",
          [
              "Clonación de prueba del repositorio desde GitHub en carpeta limpia.",
              "Instalación de dependencias con pip install -r requirements.txt.",
              "Ejecución completa de execute_analysis.py y analyze_engineering_dataset.py.",
              "Verificación de arranque de streamlit run app.py sin errores."
          ],
          "Meta: Ejecución reproducible confirmada de principio a fin."),
         ("27 DE DICIEMBRE", "Preparación de Exposición y Defensa Técnica", C_PURPLE, "PLANIFICADO",
          [
              "Elaboración de guion de exposición oral (tiempos por sección y reparto en equipo).",
              "Preparación de respuestas técnicas: prevención de data leakage, GroupShuffleSplit y XAI.",
              "Selección de capturas y casos de prueba en vivo para mostrar en Streamlit.",
              "Ensayo cronometrado de la presentación ejecutiva y la bitácora."
          ],
          "Meta: Equipo preparado para preguntas técnicas y demostración.")
     ]),
    # Slide 12: 28 - 29 Dic
    ("Fase 4: Entrega Final", "Bitácora Diaria: 28 y 29 de Diciembre",
     [
         ("28 DE DICIEMBRE", "Congelamiento de Versión y Checklist Final", C_PURPLE, "PLANIFICADO",
          [
              "Revisión final de entregables: 2 presentaciones .pptx, 5 reportes .md, scripts y app.py.",
              "Comprobación de que todos los gráficos y métricas coinciden exactamente con los JSON.",
              "Verificación de permisos de lectura pública del repositorio en GitHub.",
              "Respaldo local y verificación de integridad de archivos."
          ],
          "Meta: Checklist de calidad al 100% antes de la entrega."),
         ("29 DE DICIEMBRE", "Entrega Final del Proyecto Integral", C_GREEN, "HITO FINAL",
          [
              "Presentación formal de resultados, bitácora de avance y demostración en Streamlit.",
              "Entrega del enlace al repositorio colaborativo en GitHub y reportes ejecutivos.",
              "Síntesis de hallazgos: calidad de prompting vs. dependencia pasiva en estudiantes.",
              "Cierre del proyecto y registro de líneas futuras de investigación."
          ],
          "Meta: Entrega completa aprobada.")
     ])
]

for idx, (tag, title, two_days) in enumerate(days_data, start=3):
    s = prs.slides.add_slide(blank_layout)
    set_bg(s, C_LIGHT_BG)
    add_header(s, tag, title, "Registro diario de actividades, avances técnicos y entregables")

    for col_i, (date_str, day_title, color, status, bullets, deliverable) in enumerate(two_days):
        left = Inches(0.8 + col_i * 5.95)
        top = Inches(1.7)
        add_card(s, left, top, Inches(5.75), Inches(5.15), border_color=C_BORDER)

        # Left vertical accent strip
        strip = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(0.1), Inches(5.15))
        strip.fill.solid()
        strip.fill.fore_color.rgb = color
        strip.line.fill.background()

        tb = s.shapes.add_textbox(left + Inches(0.3), top + Inches(0.22), Inches(5.2), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True

        # Date + Status line
        p_date = tf.paragraphs[0]
        p_date.text = f"{date_str}   •   [{status}]"
        p_date.font.size = Pt(11)
        p_date.font.bold = True
        p_date.font.color.rgb = color
        p_date.space_after = Pt(4)

        # Day Title
        p_t = tf.add_paragraph()
        p_t.text = day_title
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY
        p_t.space_after = Pt(12)

        # Bullets
        for b in bullets:
            pb = tf.add_paragraph()
            pb.text = f"▸  {b}"
            pb.font.size = Pt(11)
            pb.font.color.rgb = C_DARK
            pb.space_after = Pt(8)

        # Deliverable box at bottom of text
        p_del = tf.add_paragraph()
        p_del.text = deliverable
        p_del.font.size = Pt(10.5)
        p_del.font.bold = True
        p_del.font.color.rgb = C_TEAL if color != C_GREEN else C_GREEN
        p_del.space_before = Pt(10)

    add_footer(s, idx, 13)

# =============================================================
# SLIDE 13: RESUMEN FINAL DE LOGROS DEL PERIODO
# =============================================================
s13 = prs.slides.add_slide(blank_layout)
set_bg(s13, C_LIGHT_BG)
add_header(s13, "Balance del Periodo", "Consolidado de Logros (10 al 29 de Diciembre)", "Impacto técnico y entregables alcanzados al cierre de la bitácora")

kpis_final = [
    ("2 Datasets", "50,000 + 2,048 Reg.", "Visión macro universitaria y seguimiento semanal de 16 semanas en Ingeniería."),
    ("9 Modelos", "Exportados (.joblib)", "Regresión Multi-Target, Clasificación Balanceada, Multiclase y Clustering."),
    ("AUC 0.8495", "Silueta 0.2733", "Mejora sustancial en detección de desempeño y cohesión de perfiles."),
    ("App Dual", "Streamlit + XAI", "Simulador interactivo en tiempo real con explicabilidad por permutación.")
]

for i, (val, sub, desc) in enumerate(kpis_final):
    left = Inches(0.8 + i * 2.98)
    add_card(s13, left, Inches(1.8), Inches(2.8), Inches(2.3), border_color=C_TEAL)
    tb = s13.shapes.add_textbox(left + Inches(0.2), Inches(2.0), Inches(2.4), Inches(1.9))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = val
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = C_TEAL

    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = C_NAVY
    p2.space_after = Pt(6)

    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_DARK

add_card(s13, Inches(0.8), Inches(4.35), Inches(11.7), Inches(2.45), border_color=C_NAVY)
tb_f = s13.shapes.add_textbox(Inches(1.1), Inches(4.55), Inches(11.1), Inches(2.05))
tf_f = tb_f.text_frame
tf_f.word_wrap = True

pf = tf_f.paragraphs[0]
pf.text = "Conclusión Ejecutiva de la Bitácora"
pf.font.size = Pt(14)
pf.font.bold = True
pf.font.color.rgb = C_NAVY
pf.space_after = Pt(8)

pf2 = tf_f.add_paragraph()
pf2.text = (
    "• Evolución continua y documentada: en 20 días el proyecto pasó de un análisis exploratorio inicial a una solución "
    "integral de Machine Learning con dos fuentes de datos, prevención de fuga de datos (GroupShuffleSplit), explicabilidad (XAI), "
    "despliegue interactivo en Streamlit y trabajo colaborativo en GitHub.\n"
    "• Hallazgo central consolidado: el beneficio académico de la IA depende de la calidad de interacción (refinamiento de prompts) "
    "y el equilibrio con el estudio tradicional, mientras que la dependencia pasiva deteriora el desempeño y eleva el riesgo de burnout."
)
pf2.font.size = Pt(11)
pf2.font.color.rgb = C_DARK

add_footer(s13, 13, 13)

prs.save(OUTPUT_PPTX)
print(f"Presentación tipo bitácora generada exitosamente en:\n{OUTPUT_PPTX}")
