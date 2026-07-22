# SMARTMED
smartmed - A multidisease prediction and early health assessment system

SmartMed is a unified, intelligent healthcare portal that bridges data science and clinical accessibility. Built natively using Python and Streamlit, the platform combines **5 separate diagnostic pipelines** into a single dashboard. It provides real-time disease risk assessments, granular probability scoring, and secure patient state handling.

---

## 🌟 Key Features

* **Multi-Disease Screening Hub:** Integrates diagnostic models for **Heart Attack Risk**, **Diabetes Screening**, **Migraine Evaluation**, **Kidney Stone Risk**, and **Thyroid Profiling**.
* **14-Feature Clinical Matrix:** Implements a comprehensive feature pipeline for heart attack evaluation matching standard clinical datasets.
* **Production-Grade State Eraser:** Solves default input caching bugs using a custom `st.session_state` purge engine to ensure clean, empty forms upon every navigation transition.
* **No-API Architecture:** Directly connects frontend interactive widgets to serialized Scikit-Learn `.pkl` models inside a single, high-performance execution runtime.
* **Granular Probability Scoring:** Utilizes `predict_proba()` to compute statistical confidence percentages, allowing detection of borderline risk cases.
* **Secure Local Authentication:** Manages user access using an embedded SQLite database with SHA-256 password hashing.

---

## 🧠 Diagnostic Models & Features

| Disease Model | Clinical Inputs Handled | Core Machine Learning Algorithm |
| :--- | :--- | :--- |
| **Heart Attack Risk** | 14 Features (Age, CP, Trestbps, Chol, FBS, RestECG, Thalach, Exang, Oldpeak, Slope, CA, Thal, Sex) | `RandomForestClassifier` |
| **Diabetes Screening** | 6 Features (Age, Weight, Height/BMI, BP Tier, HbA1c, Polydipsia, Family History) | `RandomForestClassifier` |
| **Migraine Evaluator** | 6 Features (Frequency, Duration, Pain Character, Aura, Light/Sound Phobia, Sleep Quality) | `RandomForestClassifier` |
| **Kidney Stone Risk** | 6 Features (Hydration Volume, Sodium Intake, Animal Protein, Caffeine, UTI History, Genetics) | `RandomForestClassifier` |
| **Thyroid Profiler** | 6 Features (Sex, Weight Flux, Goiter Check, Fatigue Scale, Temperature Intolerance, TSH Level) | `RandomForestClassifier` |

---

## 🏗️ System Architecture & Workflow

```text
  [ Web Browser ]
        │
        ▼ (WebSocket Pipe)
  [ Streamlit Server (Tornado Engine) ]
        │
        ├─► [ Page Navigation ] ──► (Triggers State Eraser Purge)
        │
        ├─► [ Authentication ] ──► [ SHA-256 Hasher ] ──► [ SQLite (users.db) ]
        │
        └─► [ Dashboard Diagnostic Selection ]
                     │
                     ▼
             [ Input Validation Engine ]
                     │ (Ensures non-null value parameters)
                     ▼
             [ Feature Matrix Mapping ] (Dummy Categorical Encoding)
                     │
                     ▼
             [ Pickle Model Loader ] (.pkl Files)
                     │
                     ▼
             [ Real-Time Inference Output ] (Result Class + % Probability)
