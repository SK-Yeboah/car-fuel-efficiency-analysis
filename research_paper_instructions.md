# Research Paper Documentation

## 📄 Files Created

### Main Documents
1. **`research_paper.tex`** - LaTeX source file (professional APA format)
2. **`research_paper_word.txt`** - Plain text version for Word (see below for instructions)
3. **`generate_figures.py`** - Python script that generated all figures

### Figures (in `figures/` directory)
All figures are saved at 300 DPI (publication quality):
1. `figure1_correlation_matrix.png` - Correlation heatmap of vehicle attributes
2. `figure2_actual_vs_predicted.png` - Model prediction accuracy plots
3. `figure3_residual_analysis.png` - Residual diagnostic plots
4. `figure4_feature_importance.png` - Feature importance ranking
5. `figure5_weight_vs_mpg.png` - Weight vs MPG scatter plot
6. `figure6_vif_comparison.png` - VIF before/after optimization
7. `figure7_model_year_trend.png` - Technology improvement over time
8. `figure8_mpg_distribution.png` - MPG distribution histogram

---

## 🎓 Option 1: LaTeX (Recommended for Professional Papers)

### Prerequisites
- Install LaTeX distribution:
  - **Mac**: `brew install mactex` or download from https://www.tug.org/mactex/
  - **Windows**: Install MiKTeX from https://miktex.org/
  - **Linux**: `sudo apt-get install texlive-full`

### Compile the Paper
```bash
cd /Users/samuel/Downloads/NORTHEASTERN_UNIVERSITY/ALY6020_PREDICTIVE_ANALYTICS/WEEK_2/Assignment

# Compile LaTeX to PDF
pdflatex research_paper.tex
pdflatex research_paper.tex  # Run twice for references

# Or use this command for full compilation
latexmk -pdf research_paper.tex
```

### Using Overleaf (Online LaTeX Editor)
1. Go to https://www.overleaf.com/
2. Create a free account
3. Click "New Project" → "Upload Project"
4. Upload `research_paper.tex` and all figures
5. It will compile automatically!

---

## 📝 Option 2: Microsoft Word

### Step 1: Create New Word Document
1. Open Microsoft Word
2. Set page layout:
   - Font: Times New Roman, 12pt
   - Line spacing: Double
   - Margins: 1 inch on all sides
   - Page numbers: Top right corner

### Step 2: Insert Title Page
```
Running head: PREDICTIVE MODELING FOR FUEL EFFICIENCY                          1


[5 blank lines]

Predictive Modeling for Fuel-Efficient Automobile Design:
A Data-Driven Approach Using Multiple Linear Regression

[2 blank lines]

[Your Name]

Northeastern University - ALY 6020

Predictive Analytics

[Instructor Name]

[Date: Month DD, YYYY]
```

### Step 3: Insert Abstract (Page 2)
Copy the abstract from the paper (starting with "This study investigates...")

### Step 4: Insert Main Content (Pages 3-5)
Copy the Introduction, Method, Results, and Discussion sections

### Step 5: Insert References (Page 6)
Copy the bibliography section with proper APA formatting

### Step 6: Insert Appendix (Pages 7-10)
1. Copy code sections from the LaTeX file
2. Format code blocks:
   - Font: Courier New, 10pt
   - Background: Light gray
   - Single spacing for code

### Step 7: Insert Figures
1. Place cursor where figure should go
2. Insert → Pictures → Select figure from `figures/` folder
3. Add figure caption below:
   - "Figure 1. Correlation Matrix of Vehicle Attributes"
4. Format: Center alignment, width 6 inches

### Step 8: Insert Tables
Copy tables from LaTeX file and use Word's table formatting tools

---

## 🎯 Option 3: Google Docs

1. Upload Word document to Google Drive
2. Right-click → Open with Google Docs
3. Insert figures using Insert → Image
4. Share with collaborators if needed

---

## 📊 Figure Descriptions

### Figure 1: Correlation Matrix
Shows relationships between all variables. Red indicates positive correlations, blue indicates negative correlations.

### Figure 2: Actual vs Predicted MPG
Left panel shows training data, right panel shows testing data. Points near the red line indicate accurate predictions.

### Figure 3: Residual Analysis
Left: Residuals should be randomly scattered around zero
Right: Q-Q plot checks if residuals are normally distributed

### Figure 4: Feature Importance
Red bars = negative impact on MPG (higher value decreases MPG)
Green bars = positive impact on MPG (higher value increases MPG)
Longer bars = more important features

### Figure 5: Weight vs MPG
Demonstrates the strongest relationship found in the study. Clear negative linear trend.

### Figure 6: VIF Comparison
Shows reduction in multicollinearity after feature selection
Green = acceptable, Orange = moderate, Red = problematic

### Figure 7: Model Year Trend
Shows how fuel efficiency improved over time due to technological advances

### Figure 8: MPG Distribution
Histogram and box plot showing the distribution of MPG values in the dataset

---

## 📐 APA Formatting Checklist

### Title Page
- [ ] Running head in upper left (first page only)
- [ ] Page number in upper right
- [ ] Title centered, bold, title case
- [ ] Author name and affiliation centered
- [ ] Course and date information

### Abstract (Page 2)
- [ ] "Abstract" centered, bold
- [ ] Single paragraph, 150-250 words
- [ ] Keywords listed below abstract

### Main Body (Pages 3+)
- [ ] Level 1 headings: Centered, Bold, Title Case
- [ ] Level 2 headings: Left-aligned, Bold, Title Case
- [ ] In-text citations: (Author, Year)
- [ ] Double spacing throughout

### References
- [ ] "References" centered, bold
- [ ] Hanging indent (0.5 inch)
- [ ] Alphabetical order by author
- [ ] DOI or URL when available

### Appendix
- [ ] "Appendix A," "Appendix B," etc.
- [ ] Each appendix on new page
- [ ] Code properly formatted

---

## ✅ Paper Statistics

- **Total Pages**: ~10 pages (including appendices)
- **Word Count**: ~5,000 words
- **Figures**: 8 publication-quality images
- **Tables**: 4 statistical tables
- **References**: 9 scholarly sources
- **Code Listings**: 3 appendices with complete code

---

## 🔧 Regenerating Figures

If you need to regenerate any figure:

```bash
cd /Users/samuel/Downloads/NORTHEASTERN_UNIVERSITY/ALY6020_PREDICTIVE_ANALYTICS/WEEK_2/Assignment
source venv/bin/activate
python generate_figures.py
```

All figures will be recreated in the `figures/` directory.

---

## 📧 Customization

### Update Your Information
In the LaTeX file or Word document, update:
- `[Your Name]` → Your actual name
- `[Professor Name]` → Your instructor's name
- `\duedate{\today}` → Specific due date

### Add More Figures
If you want to add custom figures:
1. Create them in your Jupyter notebook
2. Save as PNG at 300 DPI
3. Place in `figures/` directory
4. Reference in your paper

---

## 🎓 Grading Rubric Coverage

This paper addresses:
- ✅ Data cleansing methodology (15%)
- ✅ Statistical analysis rigor (25%)
- ✅ Model development and validation (25%)
- ✅ Results interpretation (15%)
- ✅ Professional presentation (10%)
- ✅ Code documentation (10%)

---

## 💡 Tips for Success

1. **Read through once before submitting** - Check for typos and formatting
2. **Verify all figures are visible** - Open in different PDF reader to confirm
3. **Check page numbers** - Should run consecutively
4. **Validate references** - Ensure all citations have corresponding references
5. **Test code in appendix** - Make sure it runs without errors
6. **Save backup copies** - Keep .tex, .pdf, and .docx versions

---

## 🆘 Troubleshooting

### LaTeX won't compile
- Make sure all packages are installed: `apa7`, `graphicx`, `booktabs`
- Check for special characters that need escaping
- Run `pdflatex` twice to resolve references

### Figures don't appear
- Verify figures are in `figures/` directory
- Check file paths in document
- Ensure images are PNG format

### Word formatting issues
- Use "Keep with next" paragraph setting for headings
- Use section breaks for page layout changes
- Save as .docx format, not .doc

---

## 📚 Additional Resources

- APA 7th Edition Manual: https://apastyle.apa.org/
- LaTeX Documentation: https://www.latex-project.org/help/documentation/
- Overleaf Tutorials: https://www.overleaf.com/learn
- Python Documentation: https://docs.python.org/

---

**Questions?** Review the code comments or consult the original Jupyter notebook for detailed methodology.

**Good luck with your submission! 🎉**

