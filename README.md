# Ultra-Fast Network Intrusion Detection System (NIDS)

A lightweight **Network Intrusion Detection System (NIDS)** powered by **Extreme Gradient Boosting (XGBoost)** and feature selection techniques. The model is designed to achieve high detection performance while minimizing computational overhead, making it suitable for near real-time network traffic analysis.

> **Capstone Project**  
> Machine Learning Course

---

## Overview

This project demonstrates that an effective intrusion detection system does not necessarily require a large number of input features. By reducing the original feature space from more than 40 network attributes to only **10 selected features**, the proposed model significantly decreases computational cost while maintaining high detection accuracy.

The project covers the complete machine learning workflow, including:

- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature selection
- Hyperparameter optimization
- Model evaluation
- Model interpretation using SHAP
- Streamlit deployment

---

## Live Demo

| Resource | Link |
|----------|------|
| Streamlit Application | *Coming Soon* |
| Project Presentation | *Coming Soon* |

---

## Dataset

The model is trained using the **UNSW-NB15** dataset, one of the most widely used benchmark datasets for modern Network Intrusion Detection System (NIDS) research.

The dataset contains normal traffic and multiple attack categories, including:

- Analysis
- Backdoor
- DoS
- Exploits
- Fuzzers
- Generic
- Reconnaissance
- Shellcode
- Worms

---

## Model Performance

The final model was obtained through extensive hyperparameter optimization.

| Metric | Result |
|--------|---------|
| Accuracy | **94.58%** |
| Attack F1-Score | **0.96** |
| False Positives | **1,152** |

The optimization process prioritizes attack detection performance while keeping false positives as low as possible to reduce alert fatigue in operational environments.

---

## Project Structure

```text
capstone-project/
│
├── data/
│   ├── raw/                     # Original UNSW-NB15 dataset
│   └── processed/               # Processed dataset with selected features
│
├── notebooks/
│   ├── 01_eda.ipynb             # Exploratory Data Analysis
│   ├── 02_modeling.ipynb        # Model training & hyperparameter tuning
│   └── 03_interpretation.ipynb  # SHAP explainability analysis
│
├── models/
│   └── best_model.pkl           # Trained XGBoost model
│
├── app/
│   └── app.py                   # Streamlit application
│
├── reports/
│   └── final_report.pdf         # Technical report
│
├── requirements.txt
└── README.md
```

---

## Technologies

- Python 3.x
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SHAP
- Matplotlib
- Seaborn
- Streamlit

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<username>/<repository>.git
cd <repository>
```

Create a virtual environment (recommended):

```bash
python -m venv .venv
```

Activate the environment.

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Launch the Streamlit application:

```bash
streamlit run app/app.py
```

The application will be available at:

```
http://localhost:8501
```

---

## Explainable AI

Model interpretability is performed using **SHAP (SHapley Additive exPlanations)** to identify the contribution of each selected feature toward the final prediction.

This provides transparency into the model's decision-making process and helps validate the selected feature subset.

---

## Future Improvements

- Real-time packet capture integration
- Multi-class attack classification
- Model optimization for edge deployment
- REST API deployment
- Docker containerization
- CI/CD pipeline integration

---

## License

This project is developed for academic purposes as part of a Machine Learning Capstone Project.

##deployment link

https://uas-mlgit-dwkw3fgtvnahrcovb2ekxz.streamlit.app/
