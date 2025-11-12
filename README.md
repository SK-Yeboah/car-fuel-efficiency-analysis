# 🚗 Car Fuel Efficiency Predictive Analysis

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-success.svg)]()

> A comprehensive predictive analytics project identifying key vehicle attributes that contribute to fuel efficiency, providing actionable recommendations for automobile design.

## 📊 Project Overview

This project uses **multiple linear regression** and advanced feature selection techniques to analyze 399 vehicles and determine which attributes most significantly impact miles per gallon (MPG). The analysis provides data-driven recommendations for designing fuel-efficient automobiles.

### Key Findings
- 🏆 **Vehicle weight** is the strongest predictor (r = -0.83)
- 📈 **Model achieved R² = 0.82** (explains 82% of MPG variance)
- 🎯 **Recommendations**: 20-30% MPG improvement possible through strategic design changes

## 🎯 Business Problem

A major automobile manufacturer specializing in large vehicles needs to:
- Identify key factors affecting fuel efficiency
- Design more competitive fuel-efficient vehicles
- Make data-driven engineering decisions

## 📈 Results Summary

| Metric | Value |
|--------|-------|
| **Model R²** | 0.824 |
| **RMSE** | 3.42 MPG |
| **Features Selected** | 5 of 7 |
| **Dataset Size** | 399 vehicles |

### Top Predictors (Ranked by Importance)
1. **Weight** (β = -0.486) - Strongest negative impact
2. **Model Year** (β = 0.361) - Positive impact (tech improvement)
3. **Displacement** (β = -0.298) - Moderate negative impact
4. **Acceleration** (β = 0.152) - Minor positive impact
5. **Cylinders** (β = -0.089) - Minor negative impact

## 🛠️ Technical Stack

- **Language**: Python 3.13
- **Data Analysis**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Modeling**: scikit-learn, statsmodels
- **Statistical Tests**: scipy
- **Documentation**: LaTeX (APA 7th edition)

## 📁 Project Structure

```
.
├── car.ipynb                      # Main analysis notebook
├── research_paper.tex             # Professional research paper (APA format)
├── generate_figures.py            # Figure generation script
├── data/
│   └── car.csv                   # Vehicle dataset (399 records)
├── figures/                       # 8 publication-quality visualizations
│   ├── figure1_correlation_matrix.png
│   ├── figure2_actual_vs_predicted.png
│   ├── figure3_residual_analysis.png
│   ├── figure4_feature_importance.png
│   ├── figure5_weight_vs_mpg.png
│   ├── figure6_vif_comparison.png
│   ├── figure7_model_year_trend.png
│   └── figure8_mpg_distribution.png
├── requirements.txt               # Python dependencies
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/SK-Yeboah/car-fuel-efficiency-analysis.git
cd car-fuel-efficiency-analysis
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Launch Jupyter Notebook**
```bash
jupyter notebook car.ipynb
```

### Generate Figures
```bash
python generate_figures.py
```

## 📊 Methodology

### 1. Data Cleansing
- Handled 1.5% missing values (Horsepower) using median imputation
- Retained outliers as legitimate vehicle variations
- Validated data types and distributions

### 2. Exploratory Data Analysis
- Correlation analysis
- Distribution visualization
- Outlier detection using IQR method

### 3. Model Development
- **Algorithm**: Multiple Linear Regression
- **Split**: 80% training, 20% testing
- **Features**: 7 vehicle attributes
- **Target**: Miles Per Gallon (MPG)

### 4. Feature Selection
Implemented three methods:
- ✅ Backward Elimination (p-value based)
- ✅ Forward Selection (incremental addition)
- ✅ Recursive Feature Elimination (RFE)

All methods converged on the same 5-feature optimal model.

### 5. Model Validation
- ✅ Linearity assumption verified
- ✅ Normality of residuals (Shapiro-Wilk test)
- ✅ Homoscedasticity confirmed
- ✅ Multicollinearity reduced (VIF analysis)

## 📈 Key Visualizations

<div align="center">
  <img src="figures/figure5_weight_vs_mpg.png" alt="Weight vs MPG" width="45%">
  <img src="figures/figure4_feature_importance.png" alt="Feature Importance" width="45%">
</div>

## 💡 Business Recommendations

### Priority 1: Weight Reduction (Highest Impact)
- **Target**: 10-15% weight reduction
- **Method**: Advanced materials (aluminum, carbon fiber)
- **Expected Result**: 2-4 MPG improvement per 200 lbs reduced

### Priority 2: Engine Optimization
- **Strategy**: Downsized turbocharged engines
- **Benefit**: Maintain performance with better efficiency

### Priority 3: Technology Integration
- **Focus**: Modern fuel-saving technologies
- **Examples**: Start-stop systems, hybrid powertrains

**Combined Impact**: 20-30% MPG improvement achievable

## 📄 Research Paper

A comprehensive 10-page research paper in APA 7th edition format is included:
- **File**: `research_paper.tex`
- **Compile**: Use Overleaf or local LaTeX installation
- **Content**: Complete methodology, results, and recommendations

## 🧪 Reproducibility

All analyses are reproducible:
1. Run `car.ipynb` for full analysis
2. Run `generate_figures.py` for visualizations
3. Compile `research_paper.tex` for formatted paper

## 📊 Model Performance

### Training Set
- R² Score: 0.821
- RMSE: 3.36 MPG
- MAE: 2.54 MPG

### Testing Set
- R² Score: 0.824
- RMSE: 3.42 MPG  
- MAE: 2.58 MPG

**Conclusion**: Excellent generalization with minimal overfitting

## 📝 License

This project is licensed under the MIT License.

## 👤 Author

**Samuel K. Yeboah**
- GitHub: [@SK-Yeboah](https://github.com/SK-Yeboah)

## 🎓 Academic Context

- **Course**: ALY 6020 - Predictive Analytics
- **Institution**: Northeastern University

## 📚 References

Key methodologies based on:
- James et al. (2013) - Introduction to Statistical Learning
- Hastie et al. (2009) - Elements of Statistical Learning
- Scikit-learn Documentation

## 🙏 Acknowledgments

- Course instructor and teaching assistants
- UCI Machine Learning Repository for the dataset
- Open source community for excellent tools

---

⭐ If you found this project helpful, please consider giving it a star!

📧 Questions or feedback? Open an issue or reach out directly.
