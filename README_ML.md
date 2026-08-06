# ML Explorer 🧠📊

An interactive Streamlit app that lets users explore and compare popular machine learning algorithms using real-world data. Designed for learners, developers, and data enthusiasts to visualize model performance and understand algorithm behavior.

---

## 🚀 Features

- 📂 Upload custom datasets or use built-in Kaggle data
- 🧠 Choose from classification, regression, or clustering algorithms
- 📊 View algorithm explanations and code walkthroughs
- 📈 Compare evaluation metrics across models
- 🎨 Interactive visualizations (confusion matrix, ROC, scatter plots)
- 📤 Export results and reports

---

## 🧬 Dataset

**Sleep Disorder Diagnosis Dataset** from Kaggle  
Features include age, BMI, sleep duration, stress level, and more.  
Supports classification (disorder type), regression (sleep duration), and clustering (lifestyle patterns).

---

## 🛠️ Tech Stack

| Layer         | Tools Used |
|---------------|------------|
| ML Algorithms | `scikit-learn`, `xgboost`, `lightgbm` |
| Data Handling | `pandas`, `numpy` |
| Visualization | `matplotlib`, `seaborn`, `plotly` |
| UI Framework  | `streamlit` |
| Evaluation    | `sklearn.metrics`, `yellowbrick` |

---

## 📁 Project Structure


ml-explorer/
│
├── 📁 data/
│   └── sleep_disorder.csv              # Raw dataset from Kaggle
│
├── 📁 notebooks/
│   ├── eda.ipynb                       # Exploratory Data Analysis
│   └── model_testing.ipynb            # Initial model experiments
│
├── 📁 src/
│   ├── 📁 preprocessing/
│   │   └── data_cleaner.py            # Missing values, encoding, scaling
│   │
│   ├── 📁 models/
│   │   ├── classification.py          # All classification models
│   │   ├── regression.py              # All regression models
│   │   └── clustering.py              # All clustering models
│   │
│   ├── 📁 evaluation/
│   │   └── metrics.py                 # Accuracy, F1, RMSE, Silhouette, etc.
│   │
│   ├── 📁 utils/
│   │   └── helpers.py                 # Reusable functions (load data, split, etc.)
│   │
│   └── 📁 ui/
│       └── streamlit_app.py           # Main Streamlit interface
│
├── 📁 assets/
│   └── images/                        # Diagrams, logos, visuals
│
├── 📁 docs/
│   └── README.md                      # Project overview and instructions
│
├── requirements.txt                  # Python dependencies
├── setup.sh                          # Optional setup script
└── .streamlit/
    └── config.toml                   # Streamlit config (theme, layout)


##### Key Design Principles
- Modular codebase: Each ML task (classification, regression, clustering) is isolated for clarity.
- Reusable utilities: Shared logic like data loading, splitting, and plotting lives in utils/.
- Streamlit-first UI: ui/streamlit_app.py is your interactive dashboard entry point.
- Notebook sandbox: Use notebooks/ for experimentation before integrating into src/.

---

### 🧩 What’s Modular Here
- load_data() → from utils/helpers.py
- train_model() → from models/classification.py, etc.
    - These functions return everything needed for evaluation and visualization.
- evaluate_model() → from evaluation/metrics.py
- Visuals are passed as a list of matplotlib/plotly figure


---

## 🧪 How to Run Locally

```bash
# Clone the repo
git clone https://github.com/yourusername/ml-explorer.git
cd ml-explorer

# Install dependencies
pip install -r requirements.txt

# Launch the app
streamlit run src/ui/streamlit_app.py
```

## 🌐 Deployment
Option 1: Streamlit Cloud (Recommended)
- Push your code to GitHub
- Go to streamlit.io/cloud
- Connect your GitHub repo
- Set the main file to src/ui/streamlit_app.py
- Deploy!
Option 2: Heroku
- Add Procfile with:
web: streamlit run src/ui/streamlit_app.py
- Add requirements.txt
- Deploy via Heroku CLI or GitHub integration

📄 License
MIT License — feel free to fork, modify, and share!

## 🙋‍♀️ Author
Ankita — Mid-level software developer passionate about backend systems, cloud tech, and machine learning.
Connect on LinkedIn or explore more projects on GitHub

---

## ✅ Deployment Checklist

- [ ] Push code to GitHub with clean structure
- [ ] Add `requirements.txt` with all dependencies
- [ ] Include `.streamlit/config.toml` for theme customization
- [ ] Test locally with `streamlit run`
- [ ] Deploy to Streamlit Cloud or Heroku

---



