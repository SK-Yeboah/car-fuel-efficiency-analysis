"""
Figure Generation Script for Research Paper
Generates all visualizations for the APA research paper appendix
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from statsmodels.stats.outliers_influence import variance_inflation_factor
import statsmodels.api as sm
import os

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 10

# Create figures directory
os.makedirs('figures', exist_ok=True)

print("="*70)
print("GENERATING FIGURES FOR RESEARCH PAPER")
print("="*70)

# Load and clean data
print("\n1. Loading and cleaning data...")
df = pd.read_csv('data/car.csv')
df_clean = df.copy()
df_clean['Horsepower'] = pd.to_numeric(df_clean['Horsepower'], errors='coerce')
hp_median = df_clean['Horsepower'].median()
df_clean['Horsepower'].fillna(hp_median, inplace=True)

# Prepare data
X = df_clean.drop('MPG', axis=1)
y = df_clean['MPG']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build model
model_full = LinearRegression()
model_full.fit(X_train, y_train)
y_train_pred = model_full.predict(X_train)
y_test_pred = model_full.predict(X_test)

train_r2 = r2_score(y_train, y_train_pred)
test_r2 = r2_score(y_test, y_test_pred)

print("   Data loaded and model built successfully!")

# FIGURE 1: Correlation Matrix
print("\n2. Generating Figure 1: Correlation Matrix...")
plt.figure(figsize=(10, 8))
correlation_matrix = df_clean.corr()
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, fmt='.3f', mask=mask, 
            cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix of Vehicle Attributes', fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('figures/figure1_correlation_matrix.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 1 saved: figures/figure1_correlation_matrix.png")

# FIGURE 2: Actual vs Predicted
print("\n3. Generating Figure 2: Actual vs Predicted MPG...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Training set
axes[0].scatter(y_train, y_train_pred, alpha=0.6, color='blue', edgecolor='black', s=40)
axes[0].plot([y_train.min(), y_train.max()], [y_train.min(), y_train.max()], 
             'r--', lw=2, label='Perfect Prediction')
axes[0].set_xlabel('Actual MPG', fontweight='bold', fontsize=11)
axes[0].set_ylabel('Predicted MPG', fontweight='bold', fontsize=11)
axes[0].set_title(f'Training Set\n$R^2$ = {train_r2:.4f}', fontweight='bold', fontsize=12)
axes[0].legend(fontsize=10)
axes[0].grid(True, alpha=0.3)

# Testing set
axes[1].scatter(y_test, y_test_pred, alpha=0.6, color='green', edgecolor='black', s=40)
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 
             'r--', lw=2, label='Perfect Prediction')
axes[1].set_xlabel('Actual MPG', fontweight='bold', fontsize=11)
axes[1].set_ylabel('Predicted MPG', fontweight='bold', fontsize=11)
axes[1].set_title(f'Testing Set\n$R^2$ = {test_r2:.4f}', fontweight='bold', fontsize=12)
axes[1].legend(fontsize=10)
axes[1].grid(True, alpha=0.3)

fig.suptitle('Actual vs Predicted MPG', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('figures/figure2_actual_vs_predicted.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 2 saved: figures/figure2_actual_vs_predicted.png")

# FIGURE 3: Residual Analysis
print("\n4. Generating Figure 3: Residual Analysis...")
residuals_train = y_train - y_train_pred

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Residuals vs Predicted
axes[0].scatter(y_train_pred, residuals_train, alpha=0.6, color='blue', edgecolor='black', s=40)
axes[0].axhline(y=0, color='r', linestyle='--', lw=2)
axes[0].set_xlabel('Predicted MPG', fontweight='bold', fontsize=11)
axes[0].set_ylabel('Residuals', fontweight='bold', fontsize=11)
axes[0].set_title('Residuals vs Predicted Values', fontweight='bold', fontsize=12)
axes[0].grid(True, alpha=0.3)

# Q-Q Plot
stats.probplot(residuals_train, dist="norm", plot=axes[1])
axes[1].set_title('Normal Q-Q Plot of Residuals', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3)

fig.suptitle('Residual Diagnostic Plots', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('figures/figure3_residual_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 3 saved: figures/figure3_residual_analysis.png")

# Backward elimination to get selected features
print("\n5. Performing feature selection...")
def backward_elimination(X, y, significance_level=0.05):
    features = list(X.columns)
    while True:
        X_with_const = sm.add_constant(X[features])
        model = sm.OLS(y, X_with_const).fit()
        p_values = model.pvalues[1:]
        max_p_value = p_values.max()
        if max_p_value > significance_level:
            feature_to_remove = p_values.idxmax()
            features.remove(feature_to_remove)
        else:
            break
    return features, model

selected_features, _ = backward_elimination(X_train, y_train)
print(f"   Selected features: {selected_features}")

# FIGURE 4: Feature Importance
print("\n6. Generating Figure 4: Feature Importance...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train[selected_features])
model_scaled = LinearRegression()
model_scaled.fit(X_train_scaled, y_train)

importance_df = pd.DataFrame({
    'Feature': selected_features,
    'Standardized_Coefficient': model_scaled.coef_,
    'Abs_Importance': np.abs(model_scaled.coef_)
}).sort_values('Abs_Importance', ascending=True)

plt.figure(figsize=(10, 6))
colors_imp = ['#e74c3c' if c < 0 else '#2ecc71' 
              for c in importance_df['Standardized_Coefficient']]
bars = plt.barh(importance_df['Feature'], importance_df['Abs_Importance'], 
                color=colors_imp, alpha=0.8, edgecolor='black', linewidth=2)
plt.xlabel('Absolute Standardized Coefficient', fontweight='bold', fontsize=12)
plt.ylabel('Feature', fontweight='bold', fontsize=12)
plt.title('Feature Importance Ranking\n(Red = Negative Impact, Green = Positive Impact)', 
          fontweight='bold', fontsize=13, pad=20)
plt.grid(True, alpha=0.3, axis='x')

# Add value labels
for i, (bar, val) in enumerate(zip(bars, importance_df['Abs_Importance'])):
    plt.text(val + 0.5, i, f'{val:.3f}', va='center', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.savefig('figures/figure4_feature_importance.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 4 saved: figures/figure4_feature_importance.png")

# FIGURE 5: Weight vs MPG
print("\n7. Generating Figure 5: Weight vs MPG Relationship...")
plt.figure(figsize=(10, 6))
plt.scatter(df_clean['Weight'], df_clean['MPG'], alpha=0.5, s=50, 
            color='steelblue', edgecolor='black')
z = np.polyfit(df_clean['Weight'], df_clean['MPG'], 1)
p = np.poly1d(z)
plt.plot(df_clean['Weight'], p(df_clean['Weight']), "r--", linewidth=3, 
         label=f'Regression Line')
plt.xlabel('Vehicle Weight (lbs)', fontweight='bold', fontsize=12)
plt.ylabel('Miles Per Gallon (MPG)', fontweight='bold', fontsize=12)
corr_weight = df_clean[['Weight', 'MPG']].corr().iloc[0, 1]
plt.title(f'Weight vs MPG Relationship\nPearson Correlation: r = {corr_weight:.3f}', 
          fontweight='bold', fontsize=13, pad=20)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('figures/figure5_weight_vs_mpg.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 5 saved: figures/figure5_weight_vs_mpg.png")

# FIGURE 6: VIF Comparison
print("\n8. Generating Figure 6: VIF Comparison...")
# VIF before optimization
vif_before = pd.DataFrame()
vif_before['Feature'] = X.columns
vif_before['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
vif_before = vif_before.sort_values('VIF', ascending=True)

# VIF after optimization
vif_after = pd.DataFrame()
vif_after['Feature'] = selected_features
vif_after['VIF'] = [variance_inflation_factor(X_train[selected_features].values, i) 
                    for i in range(len(selected_features))]
vif_after = vif_after.sort_values('VIF', ascending=True)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Before
colors1 = ['red' if v > 10 else 'orange' if v > 5 else 'green' for v in vif_before['VIF']]
axes[0].barh(vif_before['Feature'], vif_before['VIF'], color=colors1, 
             alpha=0.8, edgecolor='black', linewidth=1.5)
axes[0].axvline(x=10, color='red', linestyle='--', linewidth=2, label='High (>10)')
axes[0].axvline(x=5, color='orange', linestyle='--', linewidth=2, label='Moderate (>5)')
axes[0].set_xlabel('VIF Value', fontweight='bold', fontsize=11)
axes[0].set_ylabel('Feature', fontweight='bold', fontsize=11)
axes[0].set_title('Before Optimization\n(Full Model)', fontweight='bold', fontsize=12)
axes[0].legend(fontsize=10)
axes[0].grid(True, alpha=0.3, axis='x')

# After
colors2 = ['red' if v > 10 else 'orange' if v > 5 else 'green' for v in vif_after['VIF']]
axes[1].barh(vif_after['Feature'], vif_after['VIF'], color=colors2, 
             alpha=0.8, edgecolor='black', linewidth=1.5)
axes[1].axvline(x=10, color='red', linestyle='--', linewidth=2)
axes[1].axvline(x=5, color='orange', linestyle='--', linewidth=2)
axes[1].set_xlabel('VIF Value', fontweight='bold', fontsize=11)
axes[1].set_ylabel('Feature', fontweight='bold', fontsize=11)
axes[1].set_title('After Optimization\n(Selected Features)', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3, axis='x')

fig.suptitle('Variance Inflation Factor (VIF) Comparison', 
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('figures/figure6_vif_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 6 saved: figures/figure6_vif_comparison.png")

# FIGURE 7: Model Year Trend
print("\n9. Generating Figure 7: Model Year Trend...")
plt.figure(figsize=(10, 6))
plt.scatter(df_clean['Model Year'], df_clean['MPG'], alpha=0.5, s=50, 
            color='forestgreen', edgecolor='black')
z2 = np.polyfit(df_clean['Model Year'], df_clean['MPG'], 1)
p2 = np.poly1d(z2)
plt.plot(df_clean['Model Year'], p2(df_clean['Model Year']), "r--", linewidth=3, 
         label='Trend Line')
plt.xlabel('Model Year', fontweight='bold', fontsize=12)
plt.ylabel('Miles Per Gallon (MPG)', fontweight='bold', fontsize=12)
corr_year = df_clean[['Model Year', 'MPG']].corr().iloc[0, 1]
plt.title(f'Technology Improvement Over Time\nPearson Correlation: r = {corr_year:.3f}', 
          fontweight='bold', fontsize=13, pad=20)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('figures/figure7_model_year_trend.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 7 saved: figures/figure7_model_year_trend.png")

# FIGURE 8: Distribution of MPG
print("\n10. Generating Figure 8: MPG Distribution...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
axes[0].hist(df_clean['MPG'], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
axes[0].axvline(df_clean['MPG'].mean(), color='red', linestyle='--', linewidth=2, 
                label=f'Mean: {df_clean["MPG"].mean():.2f}')
axes[0].axvline(df_clean['MPG'].median(), color='green', linestyle='--', linewidth=2, 
                label=f'Median: {df_clean["MPG"].median():.2f}')
axes[0].set_xlabel('Miles Per Gallon (MPG)', fontweight='bold', fontsize=11)
axes[0].set_ylabel('Frequency', fontweight='bold', fontsize=11)
axes[0].set_title('Distribution of MPG', fontweight='bold', fontsize=12)
axes[0].legend(fontsize=10)
axes[0].grid(True, alpha=0.3)

# Box plot
axes[1].boxplot(df_clean['MPG'], vert=True, patch_artist=True,
                boxprops=dict(facecolor='lightblue', alpha=0.7),
                medianprops=dict(color='red', linewidth=2))
axes[1].set_ylabel('Miles Per Gallon (MPG)', fontweight='bold', fontsize=11)
axes[1].set_title('MPG Box Plot', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3, axis='y')

fig.suptitle('Miles Per Gallon (MPG) Distribution', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('figures/figure8_mpg_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Figure 8 saved: figures/figure8_mpg_distribution.png")

print("\n" + "="*70)
print("ALL FIGURES GENERATED SUCCESSFULLY!")
print("="*70)
print(f"\nTotal figures created: 8")
print(f"Location: figures/ directory")
print(f"Resolution: 300 DPI (publication quality)")
print("\nFigure list:")
print("  1. figure1_correlation_matrix.png")
print("  2. figure2_actual_vs_predicted.png")
print("  3. figure3_residual_analysis.png")
print("  4. figure4_feature_importance.png")
print("  5. figure5_weight_vs_mpg.png")
print("  6. figure6_vif_comparison.png")
print("  7. figure7_model_year_trend.png")
print("  8. figure8_mpg_distribution.png")
print("\nThese figures can now be inserted into your research paper.")
print("="*70)

