import os
import sys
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

from sklearn.model_selection import train_test_split, StratifiedKFold, KFold, cross_val_score, RandomizedSearchCV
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
from sklearn.mixture import GaussianMixture
from sklearn.decomposition import PCA

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'

DATA_PATH = r"C:\Users\Jovan\.gemini\antigravity\scratch\dataset_ia\ai_student_impact_dataset (1).csv"
PLOTS_DIR = os.path.join(BASE_DIR, "graficos")
MODELS_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Cargando dataset y aplicando Ingeniería de Características...")
df = pd.read_csv(DATA_PATH)

# Ingeniería de Características (Feature Engineering)
df['Total_Effort_Hours'] = df['Weekly_GenAI_Hours'] + df['Traditional_Study_Hours']
df['AI_Ratio'] = df['Weekly_GenAI_Hours'] / (df['Total_Effort_Hours'] + 1e-5)
df['GPA_Change'] = df['Post_Semester_GPA'] - df['Pre_Semester_GPA']

# Target binario de clasificación (Percepción Perjudicial / Riesgo)
df['Perceived_Harmful'] = np.where(
    (df['Burnout_Risk_Level'] == 'High') | (df['Perceived_AI_Dependency'] >= 7), 1, 0
)

# -------------------------------------------------------------
# GRÁFICO 1: Horas de IA por Tarea Específica
# -------------------------------------------------------------
plt.figure(figsize=(10, 5), dpi=300)
order = df.groupby('Primary_Use_Case')['Weekly_GenAI_Hours'].mean().sort_values(ascending=False).index
palette = sns.color_palette("mako", len(order))
ax = sns.barplot(
    data=df, x='Primary_Use_Case', y='Weekly_GenAI_Hours', hue='Primary_Use_Case',
    order=order, palette=palette, legend=False, edgecolor='black', linewidth=0.5
)
plt.title("Tiempo Semanal Invertido en Asistentes de IA según Tarea Específica", fontsize=13, pad=15, weight='bold')
plt.xlabel("Tarea Específica / Caso de Uso Principal", fontsize=11, labelpad=10)
plt.ylabel("Horas Semanales en IA (GenAI)", fontsize=11, labelpad=10)
plt.xticks(rotation=15, ha='right', fontsize=10)
for p in ax.patches:
    val = p.get_height()
    if val > 0:
        ax.annotate(f"{val:.2f} h",
                    (p.get_x() + p.get_width() / 2., val / 2),
                    ha='center', va='center', fontsize=11, color='white', weight='bold')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "eda_horas_por_caso_de_uso.png"))
plt.close()

# =============================================================
# PILAR 1A: REGRESIÓN DE HORAS DE IA (Con CV y Tuning)
# =============================================================
print("\n--- PILAR 1A: REGRESIÓN (Weekly_GenAI_Hours) ---")
reg_hours_features = [
    'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA', 'Primary_Use_Case',
    'Prompt_Engineering_Skill', 'Tool_Diversity', 'Paid_Subscription',
    'Institutional_Policy', 'Traditional_Study_Hours'
]
cat_reg_h = ['Major_Category', 'Year_of_Study', 'Primary_Use_Case', 'Prompt_Engineering_Skill', 'Institutional_Policy']
num_reg_h = ['Pre_Semester_GPA', 'Tool_Diversity', 'Traditional_Study_Hours', 'Paid_Subscription']

prep_reg_h = ColumnTransformer([
    ('num', StandardScaler(), num_reg_h),
    ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_reg_h)
])

X_rh_tr, X_rh_te, y_rh_tr, y_rh_te = train_test_split(
    df[reg_hours_features], df['Weekly_GenAI_Hours'], test_size=0.20, random_state=42
)

# Tuning ligero de HistGradientBoostingRegressor con RandomizedSearchCV
hgb_search = RandomizedSearchCV(
    Pipeline([('prep', prep_reg_h), ('model', HistGradientBoostingRegressor(random_state=42))]),
    param_distributions={
        'model__max_iter': [100, 150, 200],
        'model__learning_rate': [0.05, 0.1],
        'model__max_depth': [4, 6, None]
    },
    n_iter=4, cv=3, scoring='neg_root_mean_squared_error', random_state=42, n_jobs=1
)
hgb_search.fit(X_rh_tr, y_rh_tr)

reg_models_h = {
    'Ridge Baseline': Pipeline([('prep', prep_reg_h), ('model', Ridge(alpha=1.0))]),
    'HistGradientBoosting (Tuned)': hgb_search.best_estimator_,
    'Random Forest': Pipeline([('prep', prep_reg_h), ('model', RandomForestRegressor(n_estimators=40, max_depth=10, random_state=42, n_jobs=1))])
}

reg_results = {}
best_reg_h_pipe = None
best_reg_h_rmse = float('inf')

for name, pipe in reg_models_h.items():
    if name != 'HistGradientBoosting (Tuned)':
        pipe.fit(X_rh_tr, y_rh_tr)
    preds = pipe.predict(X_rh_te)
    rmse = float(np.sqrt(mean_squared_error(y_rh_te, preds)))
    mae = float(mean_absolute_error(y_rh_te, preds))
    r2 = float(r2_score(y_rh_te, preds))
    reg_results[name] = {'RMSE': rmse, 'MAE': mae, 'R2': r2}
    print(f"[{name}] RMSE: {rmse:.4f} | MAE: {mae:.4f} | R²: {r2:.4f}")
    if rmse < best_reg_h_rmse:
        best_reg_h_rmse = rmse
        best_reg_h_pipe = pipe
        best_reg_h_name = name
        best_reg_h_preds = preds

joblib.dump(best_reg_h_pipe, os.path.join(MODELS_DIR, "reg_hours_model.joblib"), compress=3)

plt.figure(figsize=(8, 5), dpi=300)
np.random.seed(42)
s_idx = np.random.choice(len(y_rh_te), 800, replace=False)
plt.scatter(y_rh_te.iloc[s_idx], best_reg_h_preds[s_idx], alpha=0.35, color='#1f77b4', edgecolors='none', s=25, label='Observaciones')
lims = [0, max(y_rh_te.max(), best_reg_h_preds.max())]
plt.plot(lims, lims, '--', color='#d62728', linewidth=2, label='Ajuste Ideal (y = x)')
plt.title(f"Regresión: Horas Reales vs. Predichas ({best_reg_h_name})", fontsize=13, weight='bold', pad=12)
plt.xlabel("Horas Semanales Reales", fontsize=11)
plt.ylabel("Horas Semanales Predichas", fontsize=11)
plt.legend(frameon=True)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "regresion_real_vs_predicho.png"))
plt.close()

# =============================================================
# PILAR 1B: NUEVOS OBJETIVOS DE REGRESIÓN (Impacto Académico)
# =============================================================
print("\n--- PILAR 1B: REGRESIÓN MULTI-TARGET (Retención y Cambio GPA) ---")
impact_features = [
    'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA', 'Primary_Use_Case',
    'Prompt_Engineering_Skill', 'Tool_Diversity', 'Paid_Subscription',
    'Institutional_Policy', 'Traditional_Study_Hours', 'Weekly_GenAI_Hours',
    'Total_Effort_Hours', 'AI_Ratio'
]
cat_imp = ['Major_Category', 'Year_of_Study', 'Primary_Use_Case', 'Prompt_Engineering_Skill', 'Institutional_Policy']
num_imp = ['Pre_Semester_GPA', 'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours', 'Weekly_GenAI_Hours', 'Total_Effort_Hours', 'AI_Ratio']

prep_imp = ColumnTransformer([
    ('num', StandardScaler(), num_imp),
    ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_imp)
])

multi_reg_results = {}
for target_col, file_key in [('Skill_Retention_Score', 'reg_retention_model.joblib'), ('GPA_Change', 'reg_gpa_change_model.joblib')]:
    X_tr, X_te, y_tr, y_te = train_test_split(df[impact_features], df[target_col], test_size=0.20, random_state=42)
    pipe_hgb = Pipeline([('prep', prep_imp), ('model', HistGradientBoostingRegressor(random_state=42, max_iter=150))])
    pipe_ridge = Pipeline([('prep', prep_imp), ('model', Ridge(alpha=1.0))])
    
    multi_reg_results[target_col] = {}
    best_p = None
    best_r = float('inf')
    for m_name, p in [('Ridge', pipe_ridge), ('HistGradientBoosting', pipe_hgb)]:
        p.fit(X_tr, y_tr)
        pr = p.predict(X_te)
        rmse = float(np.sqrt(mean_squared_error(y_te, pr)))
        mae = float(mean_absolute_error(y_te, pr))
        r2 = float(r2_score(y_te, pr))
        multi_reg_results[target_col][m_name] = {'RMSE': rmse, 'MAE': mae, 'R2': r2}
        print(f"[{target_col} - {m_name}] RMSE: {rmse:.4f} | MAE: {mae:.4f} | R²: {r2:.4f}")
        if rmse < best_r:
            best_r = rmse
            best_p = p
    joblib.dump(best_p, os.path.join(MODELS_DIR, file_key), compress=3)

# =============================================================
# PILAR 2A: CLASIFICACIÓN BINARIA BALANCEADA (Perceived_Harmful)
# =============================================================
print("\n--- PILAR 2A: CLASIFICACIÓN BINARIA BALANCEADA (Perceived_Harmful) ---")
clf_features = [
    'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA',
    'Institutional_Policy', 'Prompt_Engineering_Skill', 'Primary_Use_Case',
    'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours',
    'Weekly_GenAI_Hours', 'Total_Effort_Hours', 'AI_Ratio'
]
cat_clf = ['Major_Category', 'Year_of_Study', 'Institutional_Policy', 'Prompt_Engineering_Skill', 'Primary_Use_Case']
num_clf = ['Pre_Semester_GPA', 'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours', 'Weekly_GenAI_Hours', 'Total_Effort_Hours', 'AI_Ratio']

prep_clf = ColumnTransformer([
    ('num', StandardScaler(), num_clf),
    ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_clf)
])

X_c_tr, X_c_te, y_c_tr, y_c_te = train_test_split(
    df[clf_features], df['Perceived_Harmful'], test_size=0.20, random_state=42, stratify=df['Perceived_Harmful']
)

clf_models = {
    'Regresión Logística (Balanced)': LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42),
    'HistGradientBoosting (Balanced)': HistGradientBoostingClassifier(max_iter=150, class_weight='balanced', random_state=42),
    'Random Forest (Balanced)': RandomForestClassifier(n_estimators=50, max_depth=10, class_weight='balanced', random_state=42, n_jobs=1)
}

clf_results = {}
best_clf_f1 = -1
best_clf_pipe = None
best_clf_name = ""

for name, model in clf_models.items():
    pipe = Pipeline([('prep', prep_clf), ('model', model)])
    pipe.fit(X_c_tr, y_c_tr)
    preds = pipe.predict(X_c_te)
    probs = pipe.predict_proba(X_c_te)[:, 1]
    
    # Cross-validation AUC en train (3-fold para eficiencia)
    cv_auc = float(cross_val_score(pipe, X_c_tr, y_c_tr, cv=3, scoring='roc_auc', n_jobs=1).mean())
    
    acc = float(accuracy_score(y_c_te, preds))
    prec = float(precision_score(y_c_te, preds, zero_division=0))
    rec = float(recall_score(y_c_te, preds, zero_division=0))
    f1 = float(f1_score(y_c_te, preds, zero_division=0))
    auc = float(roc_auc_score(y_c_te, probs))
    cm = confusion_matrix(y_c_te, preds).tolist()
    
    clf_results[name] = {
        'Accuracy': acc, 'Precision': prec, 'Recall': rec, 'F1': f1, 'ROC_AUC': auc, 'CV_AUC': cv_auc, 'CM': cm
    }
    print(f"[{name}] Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f} | AUC: {auc:.4f} (CV AUC: {cv_auc:.4f})")
    if f1 > best_clf_f1:
        best_clf_f1 = f1
        best_clf_pipe = pipe
        best_clf_name = name

joblib.dump(best_clf_pipe, os.path.join(MODELS_DIR, "clf_harmful_model.joblib"), compress=3)

# Matriz de confusión del mejor clasificador balanceado
best_cm = np.array(clf_results[best_clf_name]['CM'])
plt.figure(figsize=(6.5, 5), dpi=300)
sns.heatmap(
    best_cm, annot=True, fmt='d', cmap='Blues', cbar=False,
    xticklabels=['Beneficioso (0)', 'Perjudicial (1)'],
    yticklabels=['Beneficioso (0)', 'Perjudicial (1)'],
    annot_kws={'size': 13, 'weight': 'bold'}
)
plt.title(f"Matriz de Confusión Balanceada ({best_clf_name})", fontsize=12, weight='bold', pad=12)
plt.xlabel("Predicción del Modelo", fontsize=11)
plt.ylabel("Percepción Real del Estudiante", fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "clasificacion_matriz_confusion.png"))
plt.close()

# =============================================================
# PILAR 2B: CLASIFICACIÓN MULTICLASE (Burnout_Risk_Level)
# =============================================================
print("\n--- PILAR 2B: CLASIFICACIÓN MULTICLASE (Burnout_Risk_Level) ---")
X_bm_tr, X_bm_te, y_bm_tr, y_bm_te = train_test_split(
    df[clf_features], df['Burnout_Risk_Level'], test_size=0.20, random_state=42, stratify=df['Burnout_Risk_Level']
)
burnout_pipe = Pipeline([
    ('prep', prep_clf),
    ('model', HistGradientBoostingClassifier(max_iter=150, class_weight='balanced', random_state=42))
])
burnout_pipe.fit(X_bm_tr, y_bm_tr)
bm_preds = burnout_pipe.predict(X_bm_te)
burnout_results = {
    'Accuracy': float(accuracy_score(y_bm_te, bm_preds)),
    'F1_Macro': float(f1_score(y_bm_te, bm_preds, average='macro')),
    'F1_Weighted': float(f1_score(y_bm_te, bm_preds, average='weighted')),
    'Classes': burnout_pipe.classes_.tolist()
}
print(f"[Burnout Multiclase - HistGB Balanced] Acc: {burnout_results['Accuracy']:.4f} | F1-Macro: {burnout_results['F1_Macro']:.4f}")
joblib.dump(burnout_pipe, os.path.join(MODELS_DIR, "clf_burnout_model.joblib"), compress=3)

# =============================================================
# EXPLICABILIDAD (XAI): PERMUTATION IMPORTANCE
# =============================================================
print("\n--- EXPLICABILIDAD (Permutation Importance) ---")
perm_res = permutation_importance(
    best_clf_pipe, X_c_te, y_c_te, n_repeats=5, random_state=42, scoring='f1', n_jobs=1
)
imp_df = pd.DataFrame({
    'Feature': clf_features,
    'Importance': perm_res.importances_mean
}).sort_values(by='Importance', ascending=False)
print(imp_df.head(8).to_string(index=False))

plt.figure(figsize=(9, 5), dpi=300)
top_imp = imp_df.head(10).sort_values(by='Importance', ascending=True)
plt.barh(top_imp['Feature'], top_imp['Importance'], color='#00A896', edgecolor='black', linewidth=0.5)
plt.title(f"Explicabilidad (XAI): Importancia de Variables por Permutación\n({best_clf_name} - Impacto Perjudicial)", fontsize=12, weight='bold', pad=12)
plt.xlabel("Caída promedio en F1-Score al permutar la variable", fontsize=10.5)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "explicabilidad_importancia_variables.png"))
plt.close()

# =============================================================
# PILAR 3: CLUSTERING PROFUNDO (K-Means vs GMM + Métricas)
# =============================================================
print("\n--- PILAR 3: CLUSTERING (K-Means vs GMM) ---")
cluster_features = [
    'Pre_Semester_GPA', 'Post_Semester_GPA', 'Weekly_GenAI_Hours',
    'Traditional_Study_Hours', 'Skill_Retention_Score',
    'Perceived_AI_Dependency', 'Tool_Diversity', 'Anxiety_Level_During_Exams'
]
scaler_cluster = StandardScaler()
X_clust_scaled = scaler_cluster.fit_transform(df[cluster_features])

np.random.seed(42)
eval_idx = np.random.choice(len(X_clust_scaled), 6000, replace=False)
X_eval = X_clust_scaled[eval_idx]

k_eval = []
for k in range(2, 7):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    lbls = km.fit_predict(X_eval)
    sil = float(silhouette_score(X_eval, lbls))
    db = float(davies_bouldin_score(X_eval, lbls))
    k_eval.append({'k': k, 'Inertia': float(km.inertia_), 'Silhouette': sil, 'Davies_Bouldin': db})
    print(f"K-Means k={k} -> Silueta: {sil:.4f} | Davies-Bouldin: {db:.4f}")

# Gráfico de evaluación de K
k_df = pd.DataFrame(k_eval)
fig, ax1 = plt.subplots(figsize=(8.5, 4.5), dpi=300)
ax1.plot(k_df['k'], k_df['Silhouette'], marker='o', color='#1f77b4', linewidth=2, label='Silhouette Score (Mayor es mejor)')
ax1.set_xlabel("Número de Clusters (k)", fontsize=11)
ax1.set_ylabel("Silhouette Score", color='#1f77b4', fontsize=11)
ax2 = ax1.twinx()
ax2.plot(k_df['k'], k_df['Davies_Bouldin'], marker='s', linestyle='--', color='#d62728', linewidth=2, label='Davies-Bouldin (Menor es mejor)')
ax2.set_ylabel("Davies-Bouldin Index", color='#d62728', fontsize=11)
plt.title("Evaluación de Calidad de Agrupamiento (K-Means: k=2 a 6)", fontsize=12.5, weight='bold', pad=12)
fig.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "clustering_evaluacion_k.png"))
plt.close()

# Modelo K-Means óptimo (k=4) y comparación con GaussianMixture (GMM)
kmeans_opt = KMeans(n_clusters=4, random_state=42, n_init=10)
df['Cluster'] = kmeans_opt.fit_predict(X_clust_scaled)

gmm_opt = GaussianMixture(n_components=4, random_state=42)
gmm_lbls = gmm_opt.fit_predict(X_eval)
gmm_sil = float(silhouette_score(X_eval, gmm_lbls))
gmm_db = float(davies_bouldin_score(X_eval, gmm_lbls))
print(f"GMM (k=4) -> Silueta: {gmm_sil:.4f} | Davies-Bouldin: {gmm_db:.4f}")

# PCA 2D
pca = PCA(n_components=2, random_state=42)
pca_coords = pca.fit_transform(X_clust_scaled)
df['PCA1'] = pca_coords[:, 0]
df['PCA2'] = pca_coords[:, 1]
var_exp = pca.explained_variance_ratio_

cluster_stats = df.groupby('Cluster')[cluster_features].mean()

# Mapeo dinámico robusto según centroides para evitar errores si cambia el orden
name_map = {}
for c in range(4):
    gpa = cluster_stats.loc[c, 'Post_Semester_GPA']
    ai = cluster_stats.loc[c, 'Weekly_GenAI_Hours']
    anx = cluster_stats.loc[c, 'Anxiety_Level_During_Exams']
    ret = cluster_stats.loc[c, 'Skill_Retention_Score']
    if ai > 12 and anx > 5:
        name_map[c] = "Vulnerables Hiper-Dependientes (Alta IA & Ansiedad)"
    elif gpa < 3.0:
        name_map[c] = "Estudiantes en Rezago Previo (Nivelación Necesaria)"
    elif ret > 80:
        name_map[c] = "Power Users Académicos (Máxima Retención & GPA)"
    else:
        name_map[c] = "Usuarios Tácticos Selectivos (Buen GPA / Uso Moderado)"

df['Cluster_Name'] = df['Cluster'].map(name_map)

joblib.dump({'scaler': scaler_cluster, 'kmeans': kmeans_opt, 'name_map': name_map, 'features': cluster_features},
            os.path.join(MODELS_DIR, "clustering_bundle.joblib"), compress=3)

# Gráficos PCA y Heatmap
plt.figure(figsize=(10.5, 6), dpi=300)
sample_pca = df.sample(2500, random_state=42)
sns.scatterplot(
    data=sample_pca, x='PCA1', y='PCA2', hue='Cluster_Name',
    palette=['#1f77b4', '#2ca02c', '#d62728', '#ff7f0e'], alpha=0.75, s=35, edgecolor='none'
)
plt.title("Segmentación Conductual Estudiantil (Proyección PCA 2D)", fontsize=13, weight='bold', pad=12)
plt.xlabel(f"Componente Principal 1 ({var_exp[0]*100:.1f}% var. explicada)", fontsize=11)
plt.ylabel(f"Componente Principal 2 ({var_exp[1]*100:.1f}% var. explicada)", fontsize=11)
plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=True, fontsize=9.5)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "clustering_pca_2d.png"))
plt.close()

cluster_norm = (cluster_stats - cluster_stats.min()) / (cluster_stats.max() - cluster_stats.min() + 1e-8)
cluster_norm.index = [f"C{c}: {name_map[c]}" for c in cluster_norm.index]
plt.figure(figsize=(11.5, 5.5), dpi=300)
sns.heatmap(
    cluster_norm, annot=cluster_stats.values, fmt=".2f", cmap="YlGnBu",
    cbar_kws={'label': 'Nivel Relativo Normalizado (0-1)'}, linewidths=1, linecolor='white'
)
plt.title("Radiografía Multidimensional de los 4 Arquetipos Estudiantiles (Medias Reales)", fontsize=13, weight='bold', pad=12)
plt.xticks(rotation=20, ha='right', fontsize=10)
plt.yticks(rotation=0, fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "clustering_perfiles_heatmap.png"))
plt.close()

# Guardar resumen JSON actualizado
summary = {
    'reg_results': reg_results,
    'multi_reg_results': multi_reg_results,
    'clf_results': clf_results,
    'burnout_multiclass': burnout_results,
    'xai_top_features': imp_df.to_dict(orient='records'),
    'clustering_k_eval': k_eval,
    'gmm_k4_eval': {'Silhouette': gmm_sil, 'Davies_Bouldin': gmm_db},
    'cluster_stats': {col: {str(k): float(v) for k, v in series.items()} for col, series in cluster_stats.items()},
    'name_map': {str(k): v for k, v in name_map.items()},
    'counts': {str(k): int(v) for k, v in df['Cluster_Name'].value_counts().items()},
    'pca_variance': [float(x) for x in var_exp]
}

with open(os.path.join(BASE_DIR, "resumen_modelos.json"), 'w', encoding='utf-8') as f:
    json.dump(summary, f, indent=4, ensure_ascii=False)

print("\n¡Pipeline v2.0 completado exitosamente! Modelos guardados en models/ y resultados en resumen_modelos.json")
