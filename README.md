### Income Inequality & Adult Census EDA (UCI Adult dataset)
This project is an interactive **Streamlit application** that performs Exploratory Data Analysis (EDA) on the Census Income dataset (also known as the Adult dataset).  
Users can upload any CSV file, visualize distributions, explore categorical counts, and generate correlation heatmaps.  
All generated plots are saved inside an `artifacts/` folder automatically.

---

## 🚀 Features

### ✔ Upload CSV file  
Upload any dataset and view its structure, datatypes, and sample records.

### ✔ Automatic identification of numeric & categorical columns  
The app separates numeric and object columns for appropriate visualizations.

### ✔ Visual EDA
- Histograms for numeric features  
- Bar charts for categorical features  
- Correlation heatmap for numeric variables  
- Axis labels rotated by 45 degrees for readability

### ✔ Auto-Save  
All figures are saved to `artifacts/`  
Examples:
- `age_distribution.png`
- `marital_status_counts.png`
- `numeric_correlation.png`

### ✔ Fully interactive UI  
Runs in the browser using Streamlit.

---

## 🛠️ How to Run the App

### 1. Clone this repository

```bash
git clone https://github.com/yourusername/census-eda-app.git
cd census-eda-app
```
### Install required dependencies
pip install -r requirements.txt

3. Run the Streamlit app
streamlit run app.py

4. Open in browser

Streamlit will open automatically at:

http://localhost:8501

### 📂 Project Structure
project_adult_eda/
├─ notebooks/
│  └─ EDA_Adult_Income.ipynb
├─ data/
│  └─ (optional raw downloads)
├─ artifacts/
│  ├─ age_distribution.png
│  ├─ education_counts.png
│  ├─ hours_by_income_boxplot.png
│  ├─ numeric_correlation.png
│  ├─ education_income_crosstab.csv
│  └─ adult_cleaned_snapshot.csv
├─ src/
│  └─ utils.py (helper functions for loading/plots)
├─ deploy/
│  └─ streamlit_app.py (optional)
└─ README.md

### Install instructions (brief)

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### 📁 Dataset

You can use the Adult/Census Income dataset or upload any CSV.
Sample dataset reference:
Real dataset(s) with verified public links:

UCI Adult dataset (raw data): https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data

UCI Adult names (column descriptions): https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.names
(These are public files hosted by the UCI Machine Learning Repository.)
Candidate dataset — verify link (alternative 1): Kaggle “Adult Census Income” (requires Kaggle login).
Candidate dataset — verify link (alternative 2): OpenML dataset id=1590 (“Adult”) — https://www.openml.org/d/1590

### 🧩 Technologies Used

Python 3.x

Streamlit

Pandas

NumPy

Matplotlib

Seaborn

### 🤝 Contributing

Feel free to fork this repository, submit issues, or create pull requests.

### 📜 License

This project is open-source under the MIT License.

### 🙌 Acknowledgements

Dataset originally extracted from the 1994 Census Bureau database and widely used for classification tasks.
