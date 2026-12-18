import os
import sys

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
import json

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import HistGradientBoostingRegressor, HistGradientBoostingClassifier, RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import (
    mean_squared_error, mean_absolute_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix
)
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'

DATA_PATH = r"C:\Users\Jovan\.gemini\antigravity\scratch\dataset_ia\ai_student_impact_dataset (1).csv"
PLOTS_DIR = os.path.join(BASE_DIR, "graficos")
os.makedirs(PLOTS_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Definición de impacto perjudicial:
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
plot1_path = os.path.join(PLOTS_DIR, "eda_horas_por_caso_de_uso.png")
plt.savefig(plot1_path)
plt.close()

# -------------------------------------------------------------
# 2. MODELO DE REGRESIÓN
# -------------------------------------------------------------
reg_features = [
    'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA', 'Primary_Use_Case',
    'Prompt_Engineering_Skill', 'Tool_Diversity', 'Paid_Subscription',
    'Institutional_Policy', 'Traditional_Study_Hours'
]
X_reg = df[reg_features]
y_reg = df['Weekly_GenAI_Hours']

cat_cols_reg = ['Major_Category', 'Year_of_Study', 'Primary_Use_Case', 'Prompt_Engineering_Skill', 'Institutional_Policy']
num_cols_reg = ['Pre_Semester_GPA', 'Tool_Diversity', 'Traditional_Study_Hours', 'Paid_Subscription']

preprocessor_reg = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), num_cols_reg),
        ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_cols_reg)
    ]
)

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(X_reg, y_reg, test_size=0.20, random_state=42)

reg_models = {
    'Ridge Baseline': Ridge(alpha=1.0),
    'HistGradientBoosting': HistGradientBoostingRegressor(random_state=42, max_iter=150),
    'Random Forest': RandomForestRegressor(n_estimators=40, max_depth=10, random_state=42, n_jobs=1)
}

reg_results = {}
for name, model in reg_models.items():
    pipe = Pipeline(steps=[('prep', preprocessor_reg), ('model', model)])
    pipe.fit(X_train_r, y_train_r)
    preds = pipe.predict(X_test_r)
    rmse = float(np.sqrt(mean_squared_error(y_test_r, preds)))
    mae = float(mean_absolute_error(y_test_r, preds))
    r2 = float(r2_score(y_test_r, preds))
    reg_results[name] = {'RMSE': rmse, 'MAE': mae, 'R2': r2, 'preds': preds}

best_reg_name = min(reg_results.keys(), key=lambda k: reg_results[k]['RMSE'])
best_reg_preds = reg_results[best_reg_name]['preds']

plt.figure(figsize=(8, 5), dpi=300)
np.random.seed(42)
sample_idx = np.random.choice(len(y_test_r), 800, replace=False)
plt.scatter(y_test_r.iloc[sample_idx], best_reg_preds[sample_idx], alpha=0.35, color='#1f77b4', edgecolors='none', s=25, label='Observaciones')
lims = [0, max(y_test_r.max(), best_reg_preds.max())]
plt.plot(lims, lims, '--', color='#d62728', linewidth=2, label='Ajuste Ideal (y = x)')
plt.title(f"Regresión: Valores Reales vs. Predichos ({best_reg_name})", fontsize=13, weight='bold', pad=12)
plt.xlabel("Horas Semanales Reales", fontsize=11)
plt.ylabel("Horas Semanales Predichas", fontsize=11)
plt.legend(frameon=True)
plt.tight_layout()
plot2_path = os.path.join(PLOTS_DIR, "regresion_real_vs_predicho.png")
plt.savefig(plot2_path)
plt.close()

# -------------------------------------------------------------
# 3. MODELO DE CLASIFICACIÓN
# -------------------------------------------------------------
clf_features = [
    'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA',
    'Institutional_Policy', 'Prompt_Engineering_Skill',
    'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours', 'Weekly_GenAI_Hours'
]
X_clf = df[clf_features]
y_clf = df['Perceived_Harmful']

cat_cols_clf = ['Major_Category', 'Year_of_Study', 'Institutional_Policy', 'Prompt_Engineering_Skill']
num_cols_clf = ['Pre_Semester_GPA', 'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours', 'Weekly_GenAI_Hours']

preprocessor_clf = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), num_cols_clf),
        ('cat', OneHotEncoder(drop='first', sparse_output=False), cat_cols_clf)
    ]
)

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X_clf, y_clf, test_size=0.20, random_state=42, stratify=y_clf
)

clf_models = {
    'Regresión Logística': LogisticRegression(max_iter=1000, random_state=42),
    'HistGradientBoosting': HistGradientBoostingClassifier(random_state=42, max_iter=150),
    'Random Forest': RandomForestClassifier(n_estimators=40, max_depth=10, random_state=42, n_jobs=1)
}

clf_results = {}
for name, model in clf_models.items():
    pipe = Pipeline(steps=[('prep', preprocessor_clf), ('model', model)])
    pipe.fit(X_train_c, y_train_c)
    preds = pipe.predict(X_test_c)
    probs = pipe.predict_proba(X_test_c)[:, 1]
    
    acc = float(accuracy_score(y_test_c, preds))
    prec = float(precision_score(y_test_c, preds, zero_division=0))
    rec = float(recall_score(y_test_c, preds, zero_division=0))
    f1 = float(f1_score(y_test_c, preds, zero_division=0))
    auc = float(roc_auc_score(y_test_c, probs))
    cm = confusion_matrix(y_test_c, preds).tolist()
    
    clf_results[name] = {
        'Accuracy': acc, 'Precision': prec, 'Recall': rec, 'F1': f1, 'ROC_AUC': auc,
        'CM': cm
    }

best_clf_name = max(clf_results.keys(), key=lambda k: clf_results[k]['F1'])
best_cm = np.array(clf_results[best_clf_name]['CM'])

plt.figure(figsize=(6.5, 5), dpi=300)
sns.heatmap(
    best_cm, annot=True, fmt='d', cmap='Blues', cbar=False,
    xticklabels=['Beneficioso (0)', 'Perjudicial (1)'],
    yticklabels=['Beneficioso (0)', 'Perjudicial (1)'],
    annot_kws={'size': 13, 'weight': 'bold'}
)
plt.title(f"Matriz de Confusión - Clasificación ({best_clf_name})", fontsize=13, weight='bold', pad=12)
plt.xlabel("Predicción del Modelo", fontsize=11)
plt.ylabel("Percepción Real del Estudiante", fontsize=11)
plt.tight_layout()
plot3_path = os.path.join(PLOTS_DIR, "clasificacion_matriz_confusion.png")
plt.savefig(plot3_path)
plt.close()

# -------------------------------------------------------------
# 4. CLUSTERING NO SUPERVISADO
# -------------------------------------------------------------
cluster_features = [
    'Pre_Semester_GPA', 'Post_Semester_GPA', 'Weekly_GenAI_Hours',
    'Traditional_Study_Hours', 'Skill_Retention_Score',
    'Perceived_AI_Dependency', 'Tool_Diversity', 'Anxiety_Level_During_Exams'
]

scaler_cluster = StandardScaler()
X_clust_scaled = scaler_cluster.fit_transform(df[cluster_features])

kmeans_opt = KMeans(n_clusters=4, random_state=42, n_init=10)
df['Cluster'] = kmeans_opt.fit_predict(X_clust_scaled)

pca = PCA(n_components=2, random_state=42)
pca_coords = pca.fit_transform(X_clust_scaled)
df['PCA1'] = pca_coords[:, 0]
df['PCA2'] = pca_coords[:, 1]
var_exp = pca.explained_variance_ratio_

cluster_stats = df.groupby('Cluster')[cluster_features].mean()

# Nombres descriptivos y pedagógicos exactos
name_map = {
    0: "Cluster 0: Usuarios Tácticos Selectivos (Buen GPA / Baja Diversidad)",
    1: "Cluster 1: Power Users Académicos (Máxima Retención / Alto Rendimiento)",
    2: "Cluster 2: Vulnerables Hiper-Dependientes (Hiper-IA / Alta Ansiedad)",
    3: "Cluster 3: Estudiantes en Rezago Previo (Bajo GPA Histórico / Nivelación)"
}

df['Cluster_Name'] = df['Cluster'].map(name_map)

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
plot4_path = os.path.join(PLOTS_DIR, "clustering_pca_2d.png")
plt.savefig(plot4_path)
plt.close()

# Heatmap de perfiles
cluster_norm = (cluster_stats - cluster_stats.min()) / (cluster_stats.max() - cluster_stats.min() + 1e-8)
cluster_norm.index = [name_map[c] for c in cluster_norm.index]

plt.figure(figsize=(11, 5.5), dpi=300)
sns.heatmap(
    cluster_norm, annot=cluster_stats.values, fmt=".2f", cmap="YlGnBu",
    cbar_kws={'label': 'Nivel Relativo Normalizado (0-1)'},
    linewidths=1, linecolor='white'
)
plt.title("Radiografía Multidimensional de los 4 Arquetipos Estudiantiles (Medias Reales)", fontsize=13, weight='bold', pad=12)
plt.xticks(rotation=20, ha='right', fontsize=10)
plt.yticks(rotation=0, fontsize=9.5)
plt.tight_layout()
plot5_path = os.path.join(PLOTS_DIR, "clustering_perfiles_heatmap.png")
plt.savefig(plot5_path)
plt.close()

summary = {
    'reg_results': reg_results,
    'clf_results': clf_results,
    'cluster_stats': {col: {str(k): float(v) for k, v in series.items()} for col, series in cluster_stats.items()},
    'name_map': {str(k): v for k, v in name_map.items()},
    'counts': {str(k): int(v) for k, v in df['Cluster_Name'].value_counts().items()},
    'pca_variance': [float(x) for x in var_exp]
}

for k in summary['reg_results']:
    if 'preds' in summary['reg_results'][k]:
        del summary['reg_results'][k]['preds']

summary_path = os.path.join(BASE_DIR, "resumen_modelos.json")
with open(summary_path, 'w', encoding='utf-8') as f:
    json.dump(summary, f, indent=4, ensure_ascii=False)

print(f"Completado exitosamente. Gráficos y resumen guardados en {BASE_DIR}")
