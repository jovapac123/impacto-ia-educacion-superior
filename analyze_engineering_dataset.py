import os
import json
import joblib

BASE_DIR = r"C:\Users\Jovan\.gemini\antigravity\scratch\proyecto_ia_estudiantes"
os.makedirs(os.path.join(BASE_DIR, "mpl_cache"), exist_ok=True)
os.environ["MPLCONFIGDIR"] = os.path.join(BASE_DIR, "mpl_cache")
os.environ["LOKY_MAX_CPU_COUNT"] = "4"

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import (
    HistGradientBoostingRegressor, HistGradientBoostingClassifier,
    RandomForestRegressor, RandomForestClassifier
)
from sklearn.metrics import (
    mean_squared_error, mean_absolute_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix, silhouette_score, davies_bouldin_score
)
from sklearn.inspection import permutation_importance
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'

DATA_PATH = os.path.join(BASE_DIR, "data", "engineering_ai_weekly.xlsx")
PLOTS_DIR = os.path.join(BASE_DIR, "graficos")
MODELS_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Cargando dataset longitudinal de Ingeniería (16 semanas)...")
df = pd.read_excel(DATA_PATH)
print(f"Dimensiones originales: {df.shape} | Estudiantes únicos: {df['Student ID'].nunique()}")

# Filtrar semanas asistidas (donde existe entrega y calificación)
df_att = df[df['Attendance'] == 1].copy()

# Imputar con 0 las métricas exclusivas de sesiones con IA cuando AI Access == 0
ai_only_cols = ['AI Response Reliance Score', 'Prompt Refinement Depth Score', 'AI Response Complexity Score']
for col in ai_only_cols:
    df_att[col] = df_att[col].fillna(0.0)

# Ingeniería de características
df_att['High_Performance'] = (df_att['Assignment Score'] >= 75).astype(int)
df_att['At_Risk_Score'] = (df_att['Assignment Score'] < 60).astype(int)

# -------------------------------------------------------------
# GRÁFICO EDA: Impacto de Acceso a IA por Carrera
# -------------------------------------------------------------
plt.figure(figsize=(9.5, 5), dpi=300)
df_plot = df_att.copy()
df_plot['Uso de IA'] = df_plot['AI Access'].map({0: 'Sin Acceso a IA (0)', 1: 'Con Acceso a IA (1)'})
ax = sns.barplot(
    data=df_plot, x='Course', y='Assignment Score', hue='Uso de IA',
    palette=['#6C757D', '#00A896'], errorbar='sd', edgecolor='black', linewidth=0.5
)
plt.title("Calificación Promedio por Carrera de Ingeniería según Acceso a IA", fontsize=13, weight='bold', pad=12)
plt.xlabel("Programa de Ingeniería", fontsize=11)
plt.ylabel("Calificación de Tarea (0 - 100)", fontsize=11)
plt.ylim(0, 105)
plt.xticks(rotation=12, ha='right', fontsize=9.5)
plt.legend(title="Modalidad Semanal", frameon=True)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eng_eda_calificacion_por_ia.png"))
plt.close()

# =============================================================
# PILAR 1: REGRESIÓN — PREDICCIÓN DE CALIFICACIÓN (Assignment Score)
# =============================================================
print("\n--- PILAR 1: REGRESIÓN (Assignment Score) ---")
reg_features = [
    'Course', 'Week', 'AI Access', 'Activity Type', 'AI Query Count',
    'AI Response Reliance Score', 'AI Query Depth & Structure Score',
    'AI Query Efficiency Score', 'Prompt Refinement Depth Score',
    'AI Response Complexity Score', 'AI Response Utility Score',
    'AI-Driven Problem-Solving Score', 'Structural Complexity Score', 'Content Richness Score'
]
cat_cols = ['Course', 'Activity Type']
num_cols = [c for c in reg_features if c not in cat_cols]

prep = ColumnTransformer([
    ('num', StandardScaler(), num_cols),
    ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_cols)
])

# Split agrupado por Student ID para evitar fuga longitudinal entre semanas del mismo alumno
gss = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
train_idx, test_idx = next(gss.split(df_att[reg_features], df_att['Assignment Score'], groups=df_att['Student ID']))

X_tr, X_te = df_att.iloc[train_idx][reg_features], df_att.iloc[test_idx][reg_features]
y_tr, y_te = df_att.iloc[train_idx]['Assignment Score'], df_att.iloc[test_idx]['Assignment Score']

reg_models = {
    'Ridge Baseline': Ridge(alpha=1.0),
    'HistGradientBoosting': HistGradientBoostingRegressor(max_iter=150, max_depth=5, random_state=42),
    'Random Forest': RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42, n_jobs=1)
}

reg_results = {}
best_reg_pipe = None
best_reg_rmse = float('inf')
best_reg_name = ""
best_reg_preds = None

for name, model in reg_models.items():
    pipe = Pipeline([('prep', prep), ('model', model)])
    pipe.fit(X_tr, y_tr)
    preds = pipe.predict(X_te)
    rmse = float(np.sqrt(mean_squared_error(y_te, preds)))
    mae = float(mean_absolute_error(y_te, preds))
    r2 = float(r2_score(y_te, preds))
    reg_results[name] = {'RMSE': rmse, 'MAE': mae, 'R2': r2}
    print(f"[{name}] RMSE: {rmse:.4f} | MAE: {mae:.4f} | R²: {r2:.4f}")
    if rmse < best_reg_rmse:
        best_reg_rmse = rmse
        best_reg_pipe = pipe
        best_reg_name = name
        best_reg_preds = preds

joblib.dump(best_reg_pipe, os.path.join(MODELS_DIR, "eng_reg_score_model.joblib"), compress=3)

# Gráfico Real vs Predicho
plt.figure(figsize=(8, 5), dpi=300)
plt.scatter(y_te, best_reg_preds, alpha=0.55, color='#1f77b4', edgecolors='white', linewidth=0.4, s=40, label='Entregas (Test)')
lims = [20, 102]
plt.plot(lims, lims, '--', color='#d62728', linewidth=2, label='Predicción Ideal (y = x)')
plt.title(f"Regresión (Ingeniería): Calificación Real vs. Predicha ({best_reg_name})", fontsize=12.5, weight='bold', pad=12)
plt.xlabel("Calificación Real (Assignment Score)", fontsize=11)
plt.ylabel("Calificación Predicha", fontsize=11)
plt.legend(frameon=True)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eng_regresion_real_vs_predicho.png"))
plt.close()

# =============================================================
# PILAR 2: CLASIFICACIÓN — ALTO RENDIMIENTO (>= 75)
# =============================================================
print("\n--- PILAR 2: CLASIFICACIÓN (Alto Rendimiento >= 75) ---")
y_clf_tr = df_att.iloc[train_idx]['High_Performance']
y_clf_te = df_att.iloc[test_idx]['High_Performance']

clf_models = {
    'Regresión Logística (Balanced)': LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42),
    'HistGradientBoosting (Balanced)': HistGradientBoostingClassifier(max_iter=150, max_depth=5, class_weight='balanced', random_state=42),
    'Random Forest (Balanced)': RandomForestClassifier(n_estimators=100, max_depth=10, class_weight='balanced', random_state=42, n_jobs=1)
}

clf_results = {}
best_clf_f1 = -1
best_clf_pipe = None
best_clf_name = ""

for name, model in clf_models.items():
    pipe = Pipeline([('prep', prep), ('model', model)])
    pipe.fit(X_tr, y_clf_tr)
    preds = pipe.predict(X_te)
    probs = pipe.predict_proba(X_te)[:, 1]
    
    acc = float(accuracy_score(y_clf_te, preds))
    prec = float(precision_score(y_clf_te, preds, zero_division=0))
    rec = float(recall_score(y_clf_te, preds, zero_division=0))
    f1 = float(f1_score(y_clf_te, preds, zero_division=0))
    auc = float(roc_auc_score(y_clf_te, probs))
    cm = confusion_matrix(y_clf_te, preds).tolist()
    
    clf_results[name] = {
        'Accuracy': acc, 'Precision': prec, 'Recall': rec, 'F1': f1, 'ROC_AUC': auc, 'CM': cm
    }
    print(f"[{name}] Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f} | AUC: {auc:.4f}")
    if f1 > best_clf_f1:
        best_clf_f1 = f1
        best_clf_pipe = pipe
        best_clf_name = name

joblib.dump(best_clf_pipe, os.path.join(MODELS_DIR, "eng_clf_high_perf_model.joblib"), compress=3)

# Matriz de confusión
plt.figure(figsize=(6.5, 5), dpi=300)
sns.heatmap(
    np.array(clf_results[best_clf_name]['CM']), annot=True, fmt='d', cmap='Blues', cbar=False,
    xticklabels=['Estándar (<75)', 'Sobresaliente (>=75)'],
    yticklabels=['Estándar (<75)', 'Sobresaliente (>=75)'],
    annot_kws={'size': 13, 'weight': 'bold'}
)
plt.title(f"Matriz de Confusión - Ingeniería ({best_clf_name})", fontsize=12, weight='bold', pad=12)
plt.xlabel("Predicción del Modelo", fontsize=11)
plt.ylabel("Desempeño Real", fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eng_clasificacion_matriz_confusion.png"))
plt.close()

# Explicabilidad (Permutation Importance) sobre el mejor modelo de regresión
print("\n--- EXPLICABILIDAD (Permutation Importance sobre Calificación) ---")
perm_res = permutation_importance(best_reg_pipe, X_te, y_te, n_repeats=10, random_state=42, scoring='r2', n_jobs=1)
imp_df = pd.DataFrame({
    'Feature': reg_features,
    'Importance': perm_res.importances_mean
}).sort_values(by='Importance', ascending=False)
print(imp_df.head(8).to_string(index=False))

plt.figure(figsize=(9, 5), dpi=300)
top_imp = imp_df.head(10).sort_values(by='Importance', ascending=True)
plt.barh(top_imp['Feature'], top_imp['Importance'], color='#00A896', edgecolor='black', linewidth=0.5)
plt.title(f"Explicabilidad (XAI): Variables Determinantes de la Calificación\n({best_reg_name})", fontsize=12, weight='bold', pad=12)
plt.xlabel("Importancia por Permutación (Caída en R²)", fontsize=10.5)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eng_explicabilidad_xai.png"))
plt.close()

# =============================================================
# PILAR 3: CLUSTERING LONGITUDINAL A NIVEL ESTUDIANTE (128 alumnos)
# =============================================================
print("\n--- PILAR 3: CLUSTERING LONGITUDINAL (128 Estudiantes) ---")
# Agregar métricas por Student ID a lo largo de las 16 semanas
student_agg = df.groupby(['Student ID', 'Course']).agg(
    Attendance_Rate=('Attendance', 'mean'),
    AI_Access_Rate=('AI Access', 'mean'),
    Avg_Score=('Assignment Score', 'mean'),
    Avg_Queries_When_AI=('AI Query Count', lambda s: s[df.loc[s.index, 'AI Access'] == 1].mean() if (df.loc[s.index, 'AI Access'] == 1).any() else 0),
    Avg_Reliance=('AI Response Reliance Score', 'mean'),
    Avg_Prompt_Refinement=('Prompt Refinement Depth Score', 'mean'),
    Avg_Efficiency=('AI Query Efficiency Score', 'mean'),
    Avg_Problem_Solving=('AI-Driven Problem-Solving Score', 'mean')
).reset_index()

student_agg['Avg_Reliance'] = student_agg['Avg_Reliance'].fillna(0)
student_agg['Avg_Prompt_Refinement'] = student_agg['Avg_Prompt_Refinement'].fillna(0)

cluster_cols = [
    'Attendance_Rate', 'AI_Access_Rate', 'Avg_Score',
    'Avg_Queries_When_AI', 'Avg_Reliance', 'Avg_Prompt_Refinement', 'Avg_Efficiency'
]

scaler_c = StandardScaler()
X_c_scaled = scaler_c.fit_transform(student_agg[cluster_cols])

k_eval = []
for k in range(2, 6):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    lbls = km.fit_predict(X_c_scaled)
    sil = float(silhouette_score(X_c_scaled, lbls))
    db = float(davies_bouldin_score(X_c_scaled, lbls))
    k_eval.append({'k': k, 'Silhouette': sil, 'Davies_Bouldin': db})
    print(f"k={k} -> Silueta: {sil:.4f} | Davies-Bouldin: {db:.4f}")

# Seleccionar k=3 (perfiles claros en 128 estudiantes)
kmeans_eng = KMeans(n_clusters=3, random_state=42, n_init=10)
student_agg['Cluster'] = kmeans_eng.fit_predict(X_c_scaled)

pca = PCA(n_components=2, random_state=42)
pca_coords = pca.fit_transform(X_c_scaled)
student_agg['PCA1'] = pca_coords[:, 0]
student_agg['PCA2'] = pca_coords[:, 1]
var_exp = pca.explained_variance_ratio_

c_stats = student_agg.groupby('Cluster')[cluster_cols].mean()

# Asignar nombres dinámicos según medias
name_map = {}
for c in range(3):
    score = c_stats.loc[c, 'Avg_Score']
    ref = c_stats.loc[c, 'Avg_Prompt_Refinement']
    rel = c_stats.loc[c, 'Avg_Reliance']
    if score >= c_stats['Avg_Score'].max() - 0.5:
        name_map[c] = "Estrategas de Alto Desempeño (Refinamiento Alto / Baja Dependencia)"
    elif rel >= c_stats['Avg_Reliance'].max() - 0.5:
        name_map[c] = "Dependientes de Respuesta IA (Alta Dependencia / Menor Eficiencia)"
    else:
        name_map[c] = "Regulares / Asistencia e IA Moderada"

student_agg['Cluster_Name'] = student_agg['Cluster'].map(name_map)
print("\nPerfiles longitudinales identificados:")
print(c_stats.round(2).to_string())
print("\nConteo por perfil:")
print(student_agg['Cluster_Name'].value_counts())

joblib.dump({'scaler': scaler_c, 'kmeans': kmeans_eng, 'name_map': name_map, 'features': cluster_cols},
            os.path.join(MODELS_DIR, "eng_clustering_bundle.joblib"), compress=3)

# Gráfico PCA
plt.figure(figsize=(10, 5.5), dpi=300)
sns.scatterplot(
    data=student_agg, x='PCA1', y='PCA2', hue='Cluster_Name',
    palette=['#2ca02c', '#d62728', '#1f77b4'], s=85, alpha=0.85, edgecolor='black', linewidth=0.5
)
plt.title("Segmentación Longitudinal de 128 Estudiantes de Ingeniería (PCA 2D)", fontsize=12.5, weight='bold', pad=12)
plt.xlabel(f"Componente Principal 1 ({var_exp[0]*100:.1f}% var.)", fontsize=11)
plt.ylabel(f"Componente Principal 2 ({var_exp[1]*100:.1f}% var.)", fontsize=11)
plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=True, fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eng_clustering_pca.png"))
plt.close()

# Guardar resumen JSON
eng_summary = {
    'dataset_shape': list(df.shape),
    'unique_students': int(df['Student ID'].nunique()),
    'attended_rows': int(len(df_att)),
    'mean_score_no_ai': float(df_att[df_att['AI Access'] == 0]['Assignment Score'].mean()),
    'mean_score_with_ai': float(df_att[df_att['AI Access'] == 1]['Assignment Score'].mean()),
    'reg_results': reg_results,
    'clf_results': clf_results,
    'xai_top_features': imp_df.to_dict(orient='records'),
    'clustering_k_eval': k_eval,
    'cluster_stats': {col: {str(k): float(v) for k, v in series.items()} for col, series in c_stats.items()},
    'name_map': {str(k): v for k, v in name_map.items()},
    'counts': {str(k): int(v) for k, v in student_agg['Cluster_Name'].value_counts().items()},
    'pca_variance': [float(x) for x in var_exp]
}

with open(os.path.join(BASE_DIR, "resumen_modelos_ingenieria.json"), 'w', encoding='utf-8') as f:
    json.dump(eng_summary, f, indent=4, ensure_ascii=False)

print("\n¡Análisis del dataset de Ingeniería completado exitosamente!")
